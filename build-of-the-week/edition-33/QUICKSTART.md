# Edition 33 Build of the Week — Map a computer-use task before an agent touches a screen

Time: under an hour. Cost: $0. You need: paper or a text file, and one dull, repeatable computer task.

Computer use means the model sees a screenshot, asks for one mouse or keyboard action, your program runs it, and a fresh screenshot goes back. The model never touches the machine. This exercise maps that loop for one task before any agent runs it.

## Steps

1. Pick one task with a clear end, for example "download this week's invoice PDF from the supplier portal."
2. Write the starting screenshot in words: what is on screen when the task begins?
3. List each step as three lines: SEE (what the screenshot must show), ACT (one click, type, or key press), CHECK (what the next screenshot must show before the next step).
4. Mark every PAUSE step in capitals: sending, deleting, paying, entering a password, changing account settings. A person approves at each pause, every time.
5. Write the stop rule: how many failed steps in a row end the run, and who gets told.
6. Write what stays off the test machine: no saved passwords, no customer files, no real payment method. First runs belong in a throwaway container or a spare machine.

## Done when

You have a one-page map with five or fewer action steps, at least one marked pause, a stop rule, and a named test machine. If a step cannot be written as SEE / ACT / CHECK, the task is not ready for an agent yet.

Source for how the loop works: Anthropic, Computer use tool — https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool
