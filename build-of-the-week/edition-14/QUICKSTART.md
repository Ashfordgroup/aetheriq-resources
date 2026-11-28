# Edition 14 Build of the Week — Run a model on your own machine with llama.cpp 1.0

Time: under one hour. Cost: $0. Data leaves your machine: none.

## What you build
A small open language model running on your own computer, served through llama.cpp's built-in server, which accepts the same request format as the OpenAI and Anthropic APIs. This is the API contract from Edition 14, running locally.

## Steps
1. Install llama.cpp. On macOS: `brew install llama.cpp`. On Windows or Linux, use the release build or build guide in the repo: https://github.com/ggml-org/llama.cpp
2. Download one small model in GGUF format from Hugging Face (a 3B–8B model in a Q4 quantization fits most laptops).
3. Start the server: `llama-server -m <model-file>.gguf` — it listens on http://localhost:8080 by default.
4. Open http://localhost:8080 in your browser and send one prompt in the built-in chat view.
5. Send the same prompt as an API call from a terminal: `curl http://localhost:8080/v1/chat/completions -H "Content-Type: application/json" -d '{"messages":[{"role":"user","content":"Say hello in one line."}]}'`
6. Read the response: a status, then JSON data. Compare it with the request/response steps in Edition 14.

## Checks
- If the server will not start, the model file is usually too large for your RAM; pick a smaller quantization.
- Keep the server on localhost. Do not expose it to the public internet without a password and a firewall rule.

## License note
llama.cpp is MIT licensed. Each model file carries its own license — check the model card before any business use.
