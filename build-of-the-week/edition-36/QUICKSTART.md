# Edition 36 — Scope One Tool Call Before You Automate It (under an hour)

Goal: take one action you want an AI to perform, and write down its tool definition, its permission tiers, and its refusal rules — before any agent runs it live.

You need: one real task (for example, "look up an order" or "check stock"), and the API or agent tool you plan to use. No live customer data; use test records.

## Steps

1. **Write the tool definition (10 min).** Give the tool a name that says what it does (`get_order`, not `helper`). Write a description of three to four sentences: what it does, when to use it, when not to, and what each argument means. The model picks tools from their descriptions, so a vague description gets vague calls.
2. **Set the schema (10 min).** List each argument, its type, and whether it is required. Turn strict mode on where your provider offers it, so arguments must match the schema. If strict mode is off, write the checks your own code will run before the tool acts (format, range, allowed values).
3. **Split the permission tiers (10 min).** List every action the tool can take and mark each one: read-only (runs at once), write (runs only inside set limits, such as an amount cap), or approval-first (a person says yes before it runs — payments, refunds, sends, deletes). A tool that mixes tiers gets split or gated per action.
4. **Run three test calls by hand (15 min).** (a) A normal request: check the model fills the schema correctly. (b) A bad input: a missing field or a malformed ID — the call must come back as an error result with a useful message, not a guess. (c) A request the tool should refuse: outside its limits or its job — confirm nothing runs and the refusal is recorded.
5. **Set the loop limits (5 min).** Write down the most tool calls allowed per task, and what happens when the limit is hit. An agent loop with no cap can retry a failing call all day.
6. **Write the one-page record (10 min).** Tool name, owner, what it is allowed to do, its tiers, its limits, and how you switch it off. This is the page the December 3 Justice Department guidance points at: what the AI was authorized to do, who oversaw it, and whether you could restrict it.

## Pass check

- The description alone tells a new hire when to use the tool and when not to.
- Every write action has a limit or an approval step, in writing.
- All three test calls behaved as planned: one ran, one errored cleanly, one was refused with nothing executed.
- You can name who can switch the tool off, and how.

Source for the mechanics: Anthropic's Claude API tool-use documentation, summarized at https://agentwright.app/wiki/tool-use/
