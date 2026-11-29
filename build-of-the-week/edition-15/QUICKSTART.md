# Build of the Week — Edition 15: Ternary Bonsai 2.5 27B on a Laptop

Run a 27B agent model from a 5.93 GB file, on your own machine. Under one hour. No data leaves the machine.

## What you need
- A computer with about 8 GB of free disk and 8 GB of RAM (more is better)
- llama.cpp, release b11556 or newer (the model card's stated minimum for the Q2_0 file)
- About 20 minutes for the download on a home connection

## Steps
1. Install llama.cpp for your system from the llama.cpp project releases, or with your package manager.
2. Download the model file from Hugging Face (Apache 2.0):
   `hf download prism-ml/Ternary-Bonsai-2.5-27B-GGUF Ternary-Bonsai-2.5-27B-Q2_0.gguf --local-dir .`
   If you do not use the Hugging Face CLI, download the same file from the model's Files tab in your browser.
3. Start the model in chat mode:
   `llama-cli -m Ternary-Bonsai-2.5-27B-Q2_0.gguf -p "You are a helpful assistant." -cnv`
4. Test it with a tool-style task: paste a short list of orders and ask for a table sorted by total, with the math shown.
5. Check the answers by hand. A compressed model can still make arithmetic errors — verify before you trust.
6. Optional: start the built-in server (`llama-server -m Ternary-Bonsai-2.5-27B-Q2_0.gguf`) and send one prompt from a second program.

## What to expect
Prism ML reports a tool-calling average of 77.2 for this build, against 77.7 for the full-precision model — the maker's own figures, not an independent test. Speed depends on your hardware.

## Safety
Run models only from sources you trust, and keep private documents out of any shared machine. Model card, read 2026-11-29 via the Hugging Face API and weekly coverage: prism-ml/Ternary-Bonsai-2.5-27B-GGUF on Hugging Face, license Apache 2.0.
