# AI Multi-Model Router

An AI application that demonstrates **multi-LLM routing, comparison, and selection strategies** in real-world AI systems.

This project focuses on **how to choose and orchestrate large language models** based on cost, quality, and usage scenarios.

---

## Why this project

In production AI systems, a single LLM is rarely sufficient.

Different models have different characteristics:
- Cost
- Response quality
- Latency
- Stability

This project explores how to build a **model routing layer** that dynamically selects or compares LLMs based on business strategy.

---

## What it does

- Provides a unified interface for multiple LLM providers (OpenAI-compatible)
- Supports multiple routing strategies:
  - `compare` – side-by-side comparison of multiple models
  - `cheap_first` – prioritize lower-cost models
  - `quality_first` – prioritize higher-quality models
- Outputs structured comparison results
- Supports JSON export for evaluation and analysis
- Runs **without API keys** using a local stub mode

---

## Architecture Overview

