# grok-x-pulse

A tiny open-source CLI that turns Grok's live view of X into a structured,
source-linked briefing on any topic.

It calls the xAI API (OpenAI-compatible endpoint) with live search enabled,
and prints a compact digest: what is happening, who is saying it, and where
the disagreement is. Built as a small, readable reference for using Grok as a
real-time research backend.

## Why

Most LLM tools answer from static training data. Grok can search X and the
web as of *now*. This project wraps that one capability in a tool small enough
to read in one sitting, and uses it the way it is strongest: fast situational
awareness on topics that are moving today.

## Usage

```bash
pip install -r requirements.txt
export XAI_API_KEY=...        # your xAI API key
python grok_x_pulse.py "semiconductor export controls"
python grok_x_pulse.py "local election results" --sources 12 --lang ja
```

Without an API key, `--demo` prints a sample briefing so you can see the
output format:

```bash
python grok_x_pulse.py "any topic" --demo
```

`--json` emits the briefing as a machine-readable envelope, so other tools
can consume it:

```bash
python grok_x_pulse.py "any topic" --demo --json
```

## Output

- **Summary** — 3-5 bullet digest of the current state of the topic
- **Key voices** — notable accounts/posts driving the conversation
- **Disagreement** — where credible sources conflict
- **Sources** — links for every claim

## Roadmap

- Scheduled digests (cron) with diff-only updates
- Watchlist mode: track N topics and report only what changed

## License

MIT
