from __future__ import annotations

import json
import os
import sys

import httpx


def main() -> int:
    event = json.loads(os.environ["EVENT_JSON"])
    alias = event.get("alias", "")
    env_name = {
        "muse_storyboard": "MUSE_STORYBOARD_WORKER_URL",
        "muse_character": "MUSE_CHARACTER_WORKER_URL",
        "muse_background": "MUSE_BACKGROUND_WORKER_URL",
        "muse_audio": "MUSE_AUDIO_WORKER_URL",
        "muse_produksi": "MUSE_PRODUKSI_WORKER_URL",
        "muse_qc": "MUSE_QC_WORKER_URL",
    }.get(alias)
    if not env_name:
        print(f"Unknown alias: {alias}", file=sys.stderr)
        return 2
    endpoint = os.environ.get(env_name, "")
    if not endpoint:
        print(f"Missing secret for {env_name}", file=sys.stderr)
        return 3
    headers = {"Content-Type": "application/json"}
    if os.environ.get("WORKER_SHARED_SECRET"):
        headers["X-Worker-Secret"] = os.environ["WORKER_SHARED_SECRET"]
    with httpx.Client(timeout=300) as client:
        response = client.post(endpoint, headers=headers, json=event)
    print(f"Worker response: HTTP {response.status_code}")
    print(response.text[:1000])
    return 0 if response.is_success else 4


if __name__ == "__main__":
    raise SystemExit(main())
