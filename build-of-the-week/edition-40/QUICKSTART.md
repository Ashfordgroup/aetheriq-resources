# Edition 40 Build of the Week — Give one AI workflow a trace you can open

Time: under an hour. You need: one AI workflow your team already runs, and a place to view traces (any OpenTelemetry-compatible backend, or a simple log file to start).

## Fields to record
- Root span: the whole run, with a trace ID shared by every step.
- Model-call span: provider, model name, input tokens, output tokens, cached tokens, finish reason, prompt version.
- Tool-call span: tool name, call ID, time taken, error type if it failed.
- Cost on each model span: tokens × the price on the provider's pricing page.

## Steps
1. Pick one workflow. Write down its usual cost and usual time, if you know them.
2. Add the root span and the child spans above. Keep prompts and answers out of the record by default.
3. Run 10 real tasks through the workflow.
4. Open the slowest trace. Name the step that owns the time.
5. Open the costliest trace. Name the step that owns the cost.
6. Write both answers down, with the trace IDs. That is your first observability report.

## Pass / fail
- Pass: you can open one bad run and point at the exact step that failed, slowed down, or cost the money.
- Fail: the record shows only that the run finished. Add the missing span and run again.
