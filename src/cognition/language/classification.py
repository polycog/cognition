"""
Selecting from amongst enumerated values
based upon natural language input
"""

import logging
from collections import Counter
from collections.abc import Generator
from contextlib import contextmanager, suppress
from dataclasses import dataclass
from enum import Enum
from string import Template
from typing import Any

from pydantic import BaseModel, create_model
from pydantic_ai import Agent as LanguageConvo
from pydantic_ai.models import Model

from .description import enum_item_doc, enum_name_doc

# ===

_logger = logging.getLogger(__name__)

# ===

DEFAULT_SCHEMA_FIELD_NAME: str = "value"
"""Default field name for response schema"""


@dataclass(frozen=True)
class EmpiricalConfidence:
    """
    Fractional confidence from
    a probabilistic process
    """

    selected: int
    """Number of positive outcomes"""

    trials: int
    """Number of opportunities"""

    def __float__(self) -> float:
        return self.selected / self.trials


def enum_schema(
    enum_type: type[Enum],
    field_name: str = DEFAULT_SCHEMA_FIELD_NAME,
) -> type[BaseModel]:
    """
    Produces a validation schema for
    producing an optional value
    from amongst a supplied enumerated type

    :param enum_type: type representing options
    :param field_name: schema field name for the enumerated type
    :return: resulting schema
    """

    fields_dict: dict[str, Any] = {field_name: enum_type | None}

    return create_model(enum_type.__name__, **fields_dict)


# pylint: disable=too-few-public-methods
class _ClassifierBase[T: Enum]:
    """
    Shared parts of :class:`EnumClassifier` and :class:`AsyncEnumClassifier`:
    the prompt, the conversation, logging, and aggregating trials
    """

    def __init__(self, enum_type: type[T], task_desc: str | None) -> None:
        """
        :param enum_type: type representing options
        :param task_desc: textual description of the task
        """

        _logger.info(
            "Creating a classifier for type %s (task: %s)",
            enum_type.__name__,
            task_desc,
        )

        self._log_info = "".join(
            (
                f"{enum_type.__name__}",
                " (",
                ", ".join(str(member.value) for member in enum_type),
                ")",
            )
        )

        # ===

        self._schema = enum_schema(enum_type)

        # ===

        task_prefix = ""
        if task_desc:
            task_prefix = f"== Context ==\n{ task_desc }\n\n"

        prompt_prefix: str = "".join(
            (
                task_prefix,
                "== Task Description ==",
                "\n",
                "Your task is to select an option from the supplied schema ",
                "that best categorizes the utterance.",
                "\n\n",
                f"== Schema: { enum_name_doc(enum_type) } ==",
                "\n",
                "Each option below takes the form of valid JSON to return, ",
                "followed by a short description of its meaning.",
                "\n\n",
                "\n".join(
                    f"* { self._schema(value=item).model_dump_json() }\n  { enum_item_doc(item) }"
                    for item in enum_type
                ),
                "\n",
                f"* { self._schema(value=None).model_dump_json() }",
                "\n",
                "  the other values do not reasonably match the utterance",
                "\n\n",
                "== Utterance ==",
                "\n",
            )
        )
        prompt_postfix: str = (
            "\n\n\n"
            "Please choose a value that best matches the utterance."
            "\n"
            "Return ONLY valid JSON from the schema."
        )

        self._template = Template(f"{ prompt_prefix }$utterance{ prompt_postfix }")

    def prompt(self, utterance: str) -> str:
        """
        Produces the prompt for a supplied utterance

        :param utterance: user input
        :return: resulting classifier llm prompt
        """

        return self._template.substitute(utterance=utterance)

    def _convo(
        self, utterance: str, llm: Model, num_trials: int, timeout_secs: int
    ) -> LanguageConvo[None, BaseModel]:
        """
        Logs and validates the request, and produces the conversation to run

        :param utterance: text to classify
        :param llm: textual model to utilize
        :param num_trials: number of classifications to perform & aggregate
        :param timeout_secs: time given per LLM call
        :return: conversation producing the schema
        """

        _logger.info(
            "Attempting to classify utterance (%s) -> %s using %s",
            utterance,
            self._log_info,
            llm.model_name,
        )

        _logger.debug(
            "Trials=%s; timeout=%ss",
            num_trials,
            timeout_secs,
        )

        if num_trials < 1:
            e = ValueError("Must perform at least one trial")

            _logger.error(e)
            raise e

        return LanguageConvo(
            model=llm,
            output_type=self._schema,
            system_prompt="You are a helpful assistant.",
            model_settings={"timeout": timeout_secs},
        )

    @staticmethod
    @contextmanager
    def _trial(t: int, results: list[T | None]) -> Generator[None]:
        """
        One trial: adds a ``None`` slot to ``results`` for the body to fill in
        (``results[t] = ...``), logs it, and swallows its errors so a failed trial
        stays ``None`` (cancellation still propagates: it isn't an ``Exception``)

        :param t: trial number
        :param results: results so far (one per trial)
        """

        results.append(None)
        _logger.debug("Trial %s: started", t)

        with suppress(Exception):
            yield

        _logger.debug("Trial %s: ended (result=%s)", t, results[t])

    @staticmethod
    def _aggregate(
        utterance: str, results: list[T | None]
    ) -> tuple[T | None, EmpiricalConfidence]:
        """
        Most common result, with the agreement across trials

        :param utterance: text that was classified
        :param results: one result per trial (``None`` for no match or a failed trial)
        :return: most common classification with confidence
        """

        top_result, top_count = Counter(results).most_common(1)[0]
        conf = EmpiricalConfidence(top_count, len(results))

        _logger.info(
            "Classification: '%s' => %s (confidence=%s)", utterance, top_result, conf
        )

        return top_result, conf


# pylint: disable=too-few-public-methods
class EnumClassifier[T: Enum](_ClassifierBase[T]):
    """
    Function to classify an utterance (with confidence)
    with respect to an enumerated type.
    (blocking; see :class:`AsyncEnumClassifier` for async code)
    """

    def __call__(
        self, utterance: str, llm: Model, num_trials: int = 3, timeout_secs: int = 10
    ) -> tuple[T | None, EmpiricalConfidence]:
        """
        Classifies the utterance (with confidence)
        based upon a timeout budget.

        :param utterance: text to classify
        :param llm: textual model to utilize
        :param num_trials: number of classifications to perform & aggregate
        :timeout_secs: time given per LLM call
        :return: most common classification with confidence
        """

        convo = self._convo(utterance, llm, num_trials, timeout_secs)
        prompt = self.prompt(utterance)

        results: list[T | None] = []
        for t in range(num_trials):
            with self._trial(t, results):
                results[t] = convo.run_sync(prompt).output.value  # type: ignore

        return self._aggregate(utterance, results)

    # pylint: disable=too-many-arguments
    # pylint: disable=too-many-positional-arguments
    @classmethod
    def classify(
        cls,
        utterance: str,
        enum_type: type[T],
        llm: Model,
        task_desc: str | None,
        num_trials: int = 3,
        timeout_secs: int = 10,
    ) -> tuple[T | None, EmpiricalConfidence]:
        """
        One-off instantiation and calling of a classifier

        :param utterance: text to classify
        :param enum_type: type representing options
        :param llm: textual model to utilize
        :param task_desc: textual description of the task
        :param num_trials: number of classifications to perform & aggregate
        :timeout_secs: time given per LLM call
        :return: most common classification with confidence
        """

        return cls(enum_type, task_desc)(utterance, llm, num_trials, timeout_secs)


# pylint: disable=too-few-public-methods
class AsyncEnumClassifier[T: Enum](_ClassifierBase[T]):
    """
    Function to classify an utterance (with confidence)
    with respect to an enumerated type, for async code:
    ``value, conf = await AsyncEnumClassifier(Intent, task)(utterance, llm)``
    """

    async def __call__(
        self, utterance: str, llm: Model, num_trials: int = 3, timeout_secs: int = 10
    ) -> tuple[T | None, EmpiricalConfidence]:
        """
        Classifies the utterance (with confidence)
        based upon a timeout budget. Trials run one after another.

        :param utterance: text to classify
        :param llm: textual model to utilize
        :param num_trials: number of classifications to perform & aggregate
        :timeout_secs: time given per LLM call
        :return: most common classification with confidence
        """

        convo = self._convo(utterance, llm, num_trials, timeout_secs)
        prompt = self.prompt(utterance)

        results: list[T | None] = []
        for t in range(num_trials):
            with self._trial(t, results):
                results[t] = (await convo.run(prompt)).output.value  # type: ignore

        return self._aggregate(utterance, results)

    # pylint: disable=too-many-arguments
    # pylint: disable=too-many-positional-arguments
    @classmethod
    async def classify(
        cls,
        utterance: str,
        enum_type: type[T],
        llm: Model,
        task_desc: str | None,
        num_trials: int = 3,
        timeout_secs: int = 10,
    ) -> tuple[T | None, EmpiricalConfidence]:
        """
        One-off instantiation and calling of a classifier

        :param utterance: text to classify
        :param enum_type: type representing options
        :param llm: textual model to utilize
        :param task_desc: textual description of the task
        :param num_trials: number of classifications to perform & aggregate
        :timeout_secs: time given per LLM call
        :return: most common classification with confidence
        """

        return await cls(enum_type, task_desc)(utterance, llm, num_trials, timeout_secs)
