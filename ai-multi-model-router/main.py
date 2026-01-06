from __future__ import annotations

import argparse

from models import load_provider_configs
from llm_client import LLMClient
from router import route
from reporting import save_report


def build_clients():
    cfgs = load_provider_configs()
    return {name: LLMClient(cfg) for name, cfg in cfgs.items()}


def main():
    parser = argparse.ArgumentParser(description="AI Multi-Model Router")
    parser.add_argument("--prompt", required=True, help="Prompt to send")
    parser.add_argument("--strategy", default="compare", choices=["compare", "cheap_first", "quality_first"])
    parser.add_argument("--out", default="", help="Optional JSON report output path")
    args = parser.parse_args()

    clients = build_clients()
    res = route(args.prompt, args.strategy, clients)

    for name, ans in res.responses.items():
        print(f"\n=== {name.upper()} ===")
        print(ans)

    if args.out:
        save_report(res, args.out)
        print(f"\n[Saved] {args.out}")


if __name__ == "__main__":
    main()
