#!/usr/bin/env python3
"""Run LLM Council seats on GPT models, in parallel.

Each job is a prompt file `<seat>.prompt.md` in --jobs DIR. For each one this
writes `<seat>.out.md` (the model's answer) or `<seat>.err.txt` (why it failed),
then prints a JSON summary to stdout.

Transport, in order of preference:
  1. Codex CLI (`codex exec`), using the user's existing Codex login.
  2. OpenAI Responses API, if OPENAI_API_KEY is set and Codex is missing
     (or --transport api is given).

Usage:
  python council_gpt.py --jobs DIR [--model M] [--effort E] [--transport auto|codex|api]

Defaults come from COUNCIL_GPT_MODEL / COUNCIL_GPT_EFFORT, else gpt-6.1-sol / medium.
Exit status: 0 if every job succeeded, 1 if some failed, 2 if all failed or no transport.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

DEFAULT_MODEL = os.environ.get("COUNCIL_GPT_MODEL", "gpt-6.1-sol")
DEFAULT_EFFORT = os.environ.get("COUNCIL_GPT_EFFORT", "medium")
TIMEOUT_S = int(os.environ.get("COUNCIL_GPT_TIMEOUT", "600"))


def run_codex(codex: str, prompt: str, out: Path, model: str, effort: str) -> None:
    # Run from an empty directory with a read-only sandbox: seats must answer
    # from the framed question alone, not by browsing the user's workspace.
    with tempfile.TemporaryDirectory(prefix="council-") as empty:
        cmd = [
            codex, "exec",
            "-m", model,
            "-c", f'model_reasoning_effort="{effort}"',
            "-s", "read-only",
            "--skip-git-repo-check",
            "--ephemeral",
            "--color", "never",
            "-C", empty,
            "-o", str(out),
            "-",  # prompt on stdin: avoids shell quoting and length limits
        ]
        proc = subprocess.run(
            cmd, input=prompt, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=TIMEOUT_S,
        )
    if proc.returncode != 0 or not out.exists() or not out.read_text(encoding="utf-8").strip():
        tail = (proc.stderr or proc.stdout or "").strip()[-2000:]
        raise RuntimeError(f"codex exec exit {proc.returncode}: {tail}")


def run_api(prompt: str, out: Path, model: str, effort: str) -> None:
    body = json.dumps({"model": model, "input": prompt, "reasoning": {"effort": effort}}).encode()
    req = urllib.request.Request(
        "https://api.openai.com/v1/responses", data=body, method="POST",
        headers={
            "Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}",
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_S) as resp:
            data = json.load(resp)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"OpenAI API HTTP {e.code}: {e.read().decode(errors='replace')[:2000]}")
    text = data.get("output_text") or "".join(
        c.get("text", "")
        for item in data.get("output", []) if item.get("type") == "message"
        for c in item.get("content", []) if c.get("type") == "output_text"
    )
    if not text.strip():
        raise RuntimeError(f"OpenAI API returned no text: {json.dumps(data)[:2000]}")
    out.write_text(text, encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--jobs", required=True, type=Path, help="directory of <seat>.prompt.md files")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--effort", default=DEFAULT_EFFORT)
    ap.add_argument("--transport", choices=["auto", "codex", "api"], default="auto")
    args = ap.parse_args()

    codex = shutil.which("codex")  # finds codex.cmd on Windows via PATHEXT
    has_key = bool(os.environ.get("OPENAI_API_KEY"))
    if args.transport == "codex" or (args.transport == "auto" and codex):
        if not codex:
            print(json.dumps({"error": "codex CLI not found on PATH"}))
            return 2
        transport = "codex"
    elif has_key:
        transport = "api"
    else:
        why = "OPENAI_API_KEY unset" if args.transport == "api" else \
            "codex CLI not on PATH and OPENAI_API_KEY unset"
        print(json.dumps({"error": f"no GPT transport: {why}"}))
        return 2

    prompts = sorted(args.jobs.glob("*.prompt.md"))
    if not prompts:
        print(json.dumps({"error": f"no *.prompt.md files in {args.jobs}"}))
        return 2

    def job(p: Path) -> dict:
        seat = p.name[: -len(".prompt.md")]
        out = p.with_name(f"{seat}.out.md")
        err = p.with_name(f"{seat}.err.txt")
        for stale in (out, err):
            stale.unlink(missing_ok=True)
        try:
            prompt = p.read_text(encoding="utf-8")
            if transport == "codex":
                run_codex(codex, prompt, out, args.model, args.effort)
            else:
                run_api(prompt, out, args.model, args.effort)
            return {"seat": seat, "ok": True, "out": str(out)}
        except Exception as e:  # report per seat; never abort the others
            err.write_text(str(e), encoding="utf-8")
            return {"seat": seat, "ok": False, "err": str(err), "reason": str(e)[:300]}

    with ThreadPoolExecutor(max_workers=len(prompts)) as pool:
        results = list(pool.map(job, prompts))

    print(json.dumps({"transport": transport, "model": args.model, "effort": args.effort,
                      "results": results}, indent=2))
    n_ok = sum(r["ok"] for r in results)
    return 0 if n_ok == len(results) else (1 if n_ok else 2)


if __name__ == "__main__":
    sys.exit(main())
