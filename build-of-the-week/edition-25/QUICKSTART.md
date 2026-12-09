# Edition 25 Build of the Week — The 25-Minute Temperature Test

Run the same prompt at two temperature settings and see, on your own work, why AI answers vary — and which setting each of your tasks needs.

## You need
- Any AI chat tool or playground that lets you set temperature (or an API key for one that does)
- One real prompt from your work (a summary, an extraction, a short draft)
- 25 minutes and the log sheet below

## Steps
1. Write your prompt once, word for word. Do not edit it during the test.
2. Set temperature to the lowest value allowed (0 or near 0). Run the prompt 10 times. Save each answer.
3. Set temperature high (1.2–1.5 if allowed). Run the same prompt 10 more times.
4. Count: how many low-temperature answers are identical or near-identical? How many high-temperature answers differ, and where — wording only, or facts and structure too?
5. Mark any answer that changed a fact, a number, or a commitment. Those are the runs that matter.
6. Decide per task: extraction, classification and anything quoted to a customer = low temperature. Drafting, naming and idea work = higher temperature is fine, with a human read before use.
7. Write the decision down where your team will see it (the prompt itself is a good place: "Run at temperature 0.2").

## Log sheet
| Run | Setting | Same as run 1? | What changed | Fact changed? |
|-----|---------|----------------|--------------|----------------|
| 1 | low | — | — | — |
| ... | | | | |
| 1 | high | — | — | — |

## What you just proved
The model scores every next token; temperature reshapes those scores; a weighted draw picks the winner. Variation is a setting, not a defect — and low temperature makes an answer repeatable, not correct. If the model's top answer is wrong, temperature 0 returns the same wrong answer every time.

From AetherIQ Edition 25, "Why Two AIs Give Different Answers". Get each edition free by email: https://aetheriqai.substack.com
