# Edition 35 — Cache-Break Audit (under an hour)

Goal: find out whether one repeated AI workflow is actually getting prompt-cache reads, and what ten runs cost.

You need: one prompt your team sends at least ten times a day, and access to the API usage fields for those calls.

## Steps

1. **Lay the prompt out stable-first (10 min).** Order it: tool definitions, then system instructions, then reference documents, then conversation history. Put anything that changes per call — dates, timestamps, customer names, the new question — after the last block you want cached.
2. **Set the breakpoint (5 min).** Use automatic caching (one top-level `cache_control` field) for a first pass, or place an explicit `cache_control` on the last stable block. Up to four breakpoints per request. Do not put the breakpoint on a block that changes every call.
3. **Check the minimum (2 min).** The cached prefix must be at least 512 tokens on current Claude models (up to 4,096 on some older ones). Shorter prefixes are skipped with no error.
4. **Log three fields per call (10 min).** From each response usage object record: `cache_creation_input_tokens` (written), `cache_read_input_tokens` (read), `input_tokens` (uncached remainder). If both cache fields are 0 on every call, nothing was cached.
5. **Run it ten times and add it up (15 min).** Cost shape on Claude: a 5-minute write costs 1.25x the base input price, a 1-hour write 2x, a read 0.1x base (0.05x on Opus 5.5 and Sonnet 5.5). A healthy run shows one write, then reads. A run of repeated writes means something early in the prompt is changing.
6. **Hunt the break (10 min).** Usual causes: a timestamp or request ID inside the system prompt, a tool list that changes order, a document re-serialized with different key order, or more than 20 new blocks between calls pushing the last write out of the lookback window. Move the changing part after the breakpoint and rerun.

## Pass check

- At least 8 of 10 runs show `cache_read_input_tokens` above zero.
- Total input cost for ten runs is lower than ten uncached runs at base price.
- You can name the one block most likely to break the cache next, and where you moved it.

Source for the mechanics and prices: Anthropic, Prompt caching, https://platform.claude.com/docs/en/build-with-claude/prompt-caching
