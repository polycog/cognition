<div align="center">

# cognition

[![Checks](https://github.com/polycog/cognition/actions/workflows/checks.yml/badge.svg)](https://github.com/polycog/cognition/actions/workflows/checks.yml)
[![PyPI Version](https://img.shields.io/pypi/v/polycog-cognition?label=PyPI&color=c47d20&labelColor=f3effa&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjIgMCAzNiAzNiIgZmlsbD0ibm9uZSI+PHBvbHlnb24gcG9pbnRzPSIyMCw0IDM0LjMsMTQuNCAyOC44LDMxLjYgMTEuMiwzMS42IDUuNywxNC40IiBzdHJva2U9IiM3YjJmYmUiIHN0cm9rZS13aWR0aD0iMi4yIi8+PGcgc3Ryb2tlPSIjYzQ3ZDIwIiBzdHJva2Utd2lkdGg9IjIiPjxsaW5lIHgxPSIyMCIgeTE9IjIwIiB4Mj0iMjAiIHkyPSI0Ii8+PGxpbmUgeDE9IjIwIiB5MT0iMjAiIHgyPSIzNC4zIiB5Mj0iMTQuNCIvPjxsaW5lIHgxPSIyMCIgeTE9IjIwIiB4Mj0iMjguOCIgeTI9IjMxLjYiLz48bGluZSB4MT0iMjAiIHkxPSIyMCIgeDI9IjExLjIiIHkyPSIzMS42Ii8+PGxpbmUgeDE9IjIwIiB5MT0iMjAiIHgyPSI1LjciIHkyPSIxNC40Ii8+PC9nPjxnIGZpbGw9IiM3YjJmYmUiPjxjaXJjbGUgY3g9IjIwIiBjeT0iNCIgcj0iMy4yIi8+PGNpcmNsZSBjeD0iMzQuMyIgY3k9IjE0LjQiIHI9IjMuMiIvPjxjaXJjbGUgY3g9IjI4LjgiIGN5PSIzMS42IiByPSIzLjIiLz48Y2lyY2xlIGN4PSIxMS4yIiBjeT0iMzEuNiIgcj0iMy4yIi8+PGNpcmNsZSBjeD0iNS43IiBjeT0iMTQuNCIgcj0iMy4yIi8+PC9nPjxjaXJjbGUgY3g9IjIwIiBjeT0iMjAiIHI9IjQuNiIgZmlsbD0iI2M0N2QyMCIvPjwvc3ZnPgo=)](https://pypi.org/project/polycog-cognition/)
[![License: FSL-1.1-ALv2](https://img.shields.io/badge/license-FSL--1.1--ALv2-blue.svg)](https://fsl.software)
![Python Version from PEP 621 TOML](https://img.shields.io/python/required-version-toml?tomlFilePath=https%3A%2F%2Fraw.githubusercontent.com%2Fpolycog%2Fcognition%2Frefs%2Fheads%2Fmain%2Fpyproject.toml)
[![DOI](https://zenodo.org/badge/1184398018.svg)](https://doi.org/10.5281/zenodo.23482676)
[![Discord](https://img.shields.io/discord/1498434981788123206?color=7289da&logo=discord&logoColor=white)](https://discord.gg/Uqhjq9vBnV)

<p>
    <a href="https://polycog.ai" target="_blank">Website</a> &bull;
    <a href="https://docs.google.com/videos/d/1ZXO49VgD3pMfTRtArF0UttE5nTFwhVnGZk2fCps2UrU/play?usp=sharing" target="_blank">Intro Video</a> &bull;
    <a href="https://cognition.polycog.ai/tutorials" target="_blank">Tutorials</a> &bull;
    <a href="https://cognition.polycog.ai/docs" target="_blank">Docs</a> &bull;
    <a href="https://cognition.polycog.ai/demos" target="_blank">Demos</a>
</p>

</div>

<!-- start intro -->
Welcome to `cognition` 🧠 a fair-source agent framework in Python developed by [Polycog, Inc.](https://polycog.ai). The framework implements a [neurosymbolic](https://en.wikipedia.org/wiki/Neuro-symbolic_AI) foundation for complex decision-making, natural language processing, structural knowledge representation, and logical & deterministic reasoning.
It enables developers to build trustworthy cognitive agents - agents that are reliable (repeatable, provably correct reasoning), steerable (programmatic enforcement of behavior directives), and explainable (causal provenance of all decisions).
<!-- end intro -->

## 📖 Table of Contents
- [Core Concepts](#core-concepts)
- [Library Structure](#library-structure)
- [Getting Started](#getting-started)
- [Documentation & Resources](#documentation--resources)

## Core concepts

### Agent Runtime Loop with `Cogent`
* **What it does:** Manages the [intelligent agent loop](https://en.wikipedia.org/wiki/Intelligent_agent), bridging internal cognitive processes with external environmental sensors and actuators. [details](https://docs.polycog.ai/ideas/cogent.html)
* **Agentic AI Equivalent:** Harness
* **Why use it:** Separates core cognitive reasoning from raw API calls. This creates a clean boundary for safety checks, API mocking, and simulation testing. ![](https://img.shields.io/badge/-Decoupled_%26_Modular-E9D5FF?style=flat-square)

### Knowledge-Augmented `DecisionProcess`
* **What it does:** Design agent behavior via a declarative, [state-driven execution machine](https://doi.org/10.1016/j.tics.2003.08.012) that matches the current environment state against explicit policy directives. [details](https://docs.polycog.ai/ideas/kadp.html)
* **Agentic AI Equivalent:** Orchestrator; DAG workflows or skills.md
* **Why use it:** Replaces non-deterministic LLM loops and brittle if-else scripts with declarative state control — enforcing safety guardrails, business logic, and policies at every step. ![](https://img.shields.io/badge/-Compliance_without_Rigidity-E9D5FF?style=flat-square)

### Structured Knowledge Representation with `WorldGraph`
* **What it does:** Declares [domain knowledge](https://doi.org/10.48550/arXiv.2506.18019) using strongly-typed, validated data models that can be inspected, queried, and mutated at runtime. [details](https://docs.polycog.ai/ideas/knowledge.html)
* **Agentic AI Equivalent:** engineered or raw prompt context
* **Why use it:** Gives agents a typed, queryable source of truth instead of relying on fragile context windows or unvalidated text blobs. ![](https://img.shields.io/badge/-Stable_%26_Grounded-E9D5FF?style=flat-square)

### 4. Language Processing with Data Models
* **What it does:** Uses LLMs for specific, constrained tasks—such as intent classification (`EnumClassifier`), generating natural language from facts (`describe_facts`), and extracting structured data (`ModelPopulator`) with [automated context engineering](https://doi.org/10.48550/arXiv.2501.10868). [details](https://docs.polycog.ai/ideas/language.html)
* **Agentic AI Equivalent:** Structured Outputs
* **Why use it:** Restricts LLM operations to strict input/output contracts, keeping non-deterministic text generation out of core control flow. ![](https://img.shields.io/badge/-Structured_%26_Safe-E9D5FF?style=flat-square)

### 5. Verifiable Logical Reasoning with `SearchPlanner`
* **What it does:** Solves planning sub-problems algorithmically to find an [optimal sequence of actions](https://doi.org/10.1109/TSSC.1968.300136) to reach a specified target state. [details](https://docs.polycog.ai/ideas/planning.html)
* **Agentic AI Equivalent:** Chain-of-Thought
* **Why use it:** Guarantees causal validity, completeness, and efficiency for complex multi-step problems without relying on probabilistic LLM guessing. ![](https://img.shields.io/badge/-Provably_Correct_%26_Explainable-E9D5FF?style=flat-square)
<!-- end intro -->

> **Note:** This project is under active development. Expect regular updates and new features!



## 🏗️ Library Structure

The library is organized into specialized subpackages to handle distinct cognitive tasks:

### `cognition.cogent`
Core modeling for your (cog)nitive ag(ent) and its surroundings.
* **`cogent`**: Defines the fundamental agent loop and behaviors.
* **`env`**: Tools for creating and interacting with environmental sensors & actuators.

### `cognition.decision`
Frameworks for managing states and decision-making processes over time.
* **`chain`**: Mechanisms for linking sequences of decisions.
* **`core`**: Core functionality for decision-making.
* **`dp`**: Functionality for knowledge-augmented decision processes.
* **`stage`**: Mechanisms for decision processes based upon singular enumerated field.
* **`state`**: Re-usable state augmentations.

### `cognition.knowledge`
Handle structured data and complex ontologies.
* **`organization`**: Modules for structuring and linking concepts.
* **`representation`**: Primitives for representing facts, schemas, and semantic relationships.

### `cognition.language`
Tools for interpreting and generating natural language.
* **`classification`**: Text categorization and intent recognition.
* **`description`**: Capabilities for generating human-readable descriptions of states or actions.
* **`population`**: Tools for extracting data from text to populate knowledge representations.

### `cognition.reasoning`
Engines for logical deduction and automated planning.
* **`planning`**: Includes `SearchPlanner` and various state exploration strategies (DFS, BFS, UCS, A*) using classes like `FrontierManager`, `PriorityQueue`, and `SearchState`. Allows you to define `Static` and `Dynamic` transition options to navigate state spaces.

### `cognition.util`
Helpful utilities to streamline your code, including...
* **`enumeration`**: self-documenting and executing data.
* **`functypes`**: convenience function type descriptors.
* **`misc`**: utility code.

## 🚀 Getting Started

```bash
pip install polycog-cognition
```

If you type-check your code (e.g., with `mypy`), install the `typing` extra to also get the third-party stubs the library relies on:

```bash
pip install "polycog-cognition[typing]"
```

Suggested exploration plan:

1. **[Tutorials](https://github.com/polycog/tutorials)**: thematic step-by-step guides, interactive Jupyter Notebooks, and complete Python reference implementations.
2. **[Examples](https://github.com/polycog/cognition/blob/main/examples/README.md)**: fully coded mini-applications.
3. **[Cookbook](https://docs.polycog.ai/cook)**: annotated recipes related to library features.

## 🤖 Using `cognition` with AI coding agents
<!-- start agents -->
* **Usage guide for agents:** [`AGENTS.md`](https://docs.polycog.ai/AGENTS.md), also shipped inside the installed package (`cognition/AGENTS.md`)
* **[llms.txt](https://docs.polycog.ai/llms.txt)**
* **Skills** plugin for building, reviewing and debugging `cognition` code: `/plugin install cognition --marketplace polycog/cognition` ([details](https://github.com/polycog/cognition/tree/main/plugins/cognition))
* Add a line like this to your own project's `AGENTS.md` / `CLAUDE.md`...

> This project uses the `cognition` library.
> Before writing code with it, run `python -m cognition.guide` to list the sections of its agent guide (for the installed version), then read the relevant ones, e.g. `python -m cognition.guide "Mental model" "Gotchas"`.
> If it isn't installed yet, read <https://docs.polycog.ai/AGENTS.md>.
<!-- end agents -->

## 📚 Documentation & Resources

For detailed technical descriptions & deep dives into the design philosophy:

* **[Documentation Home](https://docs.polycog.ai)**
* **[Key API Ideas](https://docs.polycog.ai/ideas)**
* **[Comprehensive API Reference](https://docs.polycog.ai/autoapi)**


---

© 2026 - Polycog, Inc.
