from __future__ import annotations

import json
from pathlib import Path
from router import RoutedResponse


def save_report(res: RoutedResponse, out_path: str) -> None:
    p = Path(out_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "strategy": res.strategy,
        "prompt": res.prompt,
        "responses": res.responses,
    }
    p.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
