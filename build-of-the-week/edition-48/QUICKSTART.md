# Build of the Week — Edition 48: llmfit

Find which open models fit your computer before you download one. About 15 minutes.

Source: https://github.com/AlexsJones/llmfit (MIT license; 42,459 stars when read on 2027-01-01)

## Install (pick one)
- macOS / Linux: `brew install llmfit` or `curl -fsSL https://llmfit.axjns.dev/install.sh | sh -s -- --local`
- Windows: `winget install --exact --id AlexsJones.llmfit`
- Anywhere with uv: `uvx llmfit`

## Run
1. `llmfit recommend` — prints your hardware and the ranked models.
2. Or run `llmfit` alone for the interactive list. Press `/` to filter by name.
3. `llmfit recommend --json` — same result as JSON, for scripts.
4. `llmfit info "<model name>"` — one model in detail: fit, estimate basis, and check commands.

## Read the result
- A fit score is a projection from parameter count, context length, and quantization format (GGUF, AWQ, GPTQ, EXL2). Speed figures are estimates unless the repo marks them measured on your hardware.
- Pick the highest-ranked model that fits with room to spare. A model that barely fits will be slow.
- Note the runtime it assumes (Ollama, llama.cpp, MLX, LM Studio, Docker Model Runner). Install that runtime before you download the model.

## Stop rule
If no model in the top five fits your machine, do not force a larger one. Use a hosted API for that job, or pick a smaller quantized version.
