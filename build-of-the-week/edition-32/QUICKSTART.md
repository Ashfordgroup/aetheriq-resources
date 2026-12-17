# Edition 32 quickstart: model-routing worksheet

Time: under an hour. You need 20 past AI requests, the model that handled each one if you logged it, and your own price or bill figures.

1. List the 20 requests. Remove customer names and private details.
2. Mark each job: cheap model enough, strong model needed, or unsure. Judge the work, not the length of the prompt.
3. Write the rule that would sort them. Examples: tools required, long context, money at stake, or a score above your cut line.
4. Count the split. Average cost = router cost + (strong share x average strong cost) + (cheap share x average cheap cost).
5. Add the router fee or running cost. A saving that skips the router is not a saving.
6. Circle the jobs your rule would send cheap by mistake. Those misroutes are the real test.
7. Before production, run the router and your current model on the same prompts. Compare quality, cost, and speed. Log which model answered every time.

Sources: https://arxiv.org/html/2406.18665v3 and https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-router-how-it-works
