# VoiceAI CLI — 100% Offline Speech-to-Text & Reasoning Assistant for macOS

A lightweight, zero-cost Terminal voice-to-text and AI text-refinement pipeline for Apple Silicon Macs combining **OpenAI Whisper (`mlx-whisper`)** and **DeepSeek-R1:7B (`Ollama`)**.

## Features
- **100% Offline Execution:** Runs locally on Apple Silicon GPU with zero cloud APIs or fees.
- **Native macOS Audio Support:** Uses built-in `afconvert` to decode `.m4a`, `.mp3`, `.wav`, and video files without external FFmpeg dependencies.
- **Reasoning-Powered Cleanup:** Streams DeepSeek-R1's thinking process and frames the final output cleanly.
- **Auto-Clipboard Copy (`pbcopy`):** Automatically copies the final result for instant `Command + V` pasting.
- **Interactive Post-Processing Menu:** Convert transcripts into summaries (`[s]`), tasks (`[a]`), emails (`[e]`), WhatsApp messages (`[w]`), structured notes (`[n]`), custom prompts (`[c]`), reset (`[r]`), or timestamped files (`[f]`).

## Quick Setup
1. Install [Ollama](https://ollama.com) on macOS.
2. Clone this repository and run the installer:
```bash
git clone https://github.com
cd voice-ai-mac && ./setup.sh
```
3. Type `voice` in Terminal and drag in any audio or video file.

## Credits & Open-Source Licenses
- Powered by [OpenAI Whisper](https://github.com) via [Apple MLX](https://github.com) (MIT License)
- Powered by [DeepSeek-R1](https://github.com) via [Ollama](https://ollama.com) (MIT License)
