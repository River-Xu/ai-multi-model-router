# AI Multi-Model Router

A practical AI application that demonstrates **multi-LLM routing** and **response comparison**.

## Why this project
Different LLMs vary in quality, latency, and cost. In real AI products, you often need:
- cost-first routing for simple tasks
- quality-first routing for complex tasks
- side-by-side comparison for evaluation

This project provides a small, extensible routing layer you can embed into your apps.

## Features
- Unified LLM interface (OpenAI-compatible)
- Routing strategies: `compare`, `cheap_first`, `quality_first`
- Optional JSON report export (`--out outputs/report.json`)
- Works without keys using local stub mode (so the demo always runs)

## Quick Start (Windows)
```bash
cd ai-multi-model-router
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

python main.py --prompt "Explain RAG in simple terms" --strategy compare
```

## Environment (optional)
Copy `.env.example` to `.env` and fill keys/base urls per provider.
If you keep `.env` empty, the project runs in **stub** mode.

## Example
```bash
python main.py --prompt "Summarize this requirement: OTP expires in 5 minutes" --strategy cheap_first --out outputs/out.json
```

## Project Positioning
AI application architecture project focusing on model selection and routing, not model training.
