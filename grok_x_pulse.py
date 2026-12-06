#!/usr/bin/env python3
"""grok-x-pulse: a structured, source-linked briefing on a topic,
generated from Grok's live search of X and the web via the xAI API.

Usage:
    python grok_x_pulse.py "topic" [--sources N] [--lang en|ja] [--demo]
Requires XAI_API_KEY unless --demo is given.
"""
import argparse
import json
import os
import sys
import urllib.request

API_URL = "https://api.x.ai/v1/chat/completions"
MODEL = "grok-4"

PROMPT = """You are a research backend. Research the topic below using live
search of X and the web, as of now.

Topic: {topic}

Return a briefing in {lang_name} with exactly these sections:
## Summary        - 3 to 5 bullets, current state only, no background filler
## Key voices     - notable accounts or outlets driving the conversation, 1 line each
## Disagreement   - where credible sources conflict; write "none material" if none
## Sources        - a numbered list of URLs, one per claim above

Rules: every factual claim must be backed by a source in the list.
Do not speculate. If live information is thin, say so in Summary."""

DEMO = """## Summary
- (demo) Live information would appear here, generated at run time.
## Key voices
- (demo) Notable accounts and outlets would be listed here.
## Disagreement
- (demo) none material
## Sources
- (demo) https://example.com/source
"""


def ask_grok(topic: str, lang: str) -> str:
    key = os.environ.get("XAI_API_KEY")
    if not key:
        sys.exit("XAI_API_KEY is not set (or use --demo).")
    lang_name = "Japanese" if lang == "ja" else "English"
    body = {
        "model": MODEL,
        "messages": [
            {"role": "user", "content": PROMPT.format(topic=topic, lang_name=lang_name)}
        ],
        "search_parameters": {"mode": "on", "return_citations": True},
    }
    req = urllib.request.Request(
        API_URL,
        data=json.dumps(body).encode(),
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.load(resp)
    return data["choices"][0]["message"]["content"]


def as_json(topic: str, briefing: str) -> str:
    """Wrap a briefing in a machine-readable envelope for downstream tools."""
    return json.dumps(
        {"topic": topic, "model": MODEL, "briefing": briefing},
        ensure_ascii=False,
        indent=2,
    )


def main() -> None:
    ap = argparse.ArgumentParser(description="Briefing on a topic from Grok live search.")
    ap.add_argument("topic")
    ap.add_argument("--sources", type=int, default=8, help="target number of sources (advisory)")
    ap.add_argument("--lang", choices=["en", "ja"], default="en")
    ap.add_argument("--demo", action="store_true", help="print a sample briefing, no API call")
    ap.add_argument("--json", action="store_true", help="emit the briefing as JSON")
    args = ap.parse_args()

    briefing = DEMO if args.demo else ask_grok(args.topic, args.lang)
    if args.json:
        print(as_json(args.topic, briefing))
        return
    print(f"# Pulse: {args.topic}\n")
    print(briefing)


if __name__ == "__main__":
    main()
