# Build of the Week — Edition 16: A Private Voice Assistant (Whisper + Ollama + Kokoro)

Speak to a local AI model and hear it answer — all on your own machine. About 30 minutes to set up. No audio leaves the computer.

This build is Edition 16's explainer in working form: Whisper hears (speech to text), the local model thinks (text to text), Kokoro speaks (text to speech).

## What you need
- A modern computer with a microphone
- Python 3.10 or newer
- Ollama installed
- About 30 minutes

## Steps
1. Install Ollama from ollama.com, then pull a model:
   `ollama pull qwen3:14b`
   A smaller model also works and answers faster.
2. Install Whisper.cpp for transcription:
   `git clone https://github.com/ggerganov/whisper.cpp.git`
   `cd whisper.cpp && cmake -B build && cmake --build build --config Release`
   `bash models/download-ggml-model.sh medium`
3. Install the speech and audio packages:
   `pip install kokoro pyaudio requests`
4. Save the guide's single `voice_assistant.py` script. Its flow: record 5 seconds of audio with PyAudio at 16 kHz, transcribe with the whisper-cli binary, send the transcript to Ollama at `http://localhost:11434/api/generate`, then speak the reply with Kokoro (`KPipeline(lang_code='a')`) through ffplay.
5. Run it:
   `python voice_assistant.py`
   Speak, wait for the recording window to end, and hear the answer.

## What to expect
The guide's author reports Whisper medium takes about 2–4 seconds on CPU and a full round trip about 10 seconds on modest hardware — the author's own figures, not an independent test. For a faster loop, use the Whisper `tiny` model and a smaller Ollama model.

## Safety
Everything runs locally, so no voice data goes to a cloud service. Still: do not record other people without their consent, and check your local recording rules before you use this at work.

Full guide, read first-hand on 2026-11-30: https://dev.to/everylocalai/build-a-private-voice-assistant-with-whisper-ollama-and-kokoro-tts-3400
