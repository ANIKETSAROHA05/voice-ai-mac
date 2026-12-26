#!/bin/bash
echo "🚀 Setting up VoiceAI CLI (100% Offline Whisper + DeepSeek)..."
pip3 install mlx-whisper numpy
ollama pull deepseek-r1:7b
cp voice.py ~/voice.py
grep -qxF 'alias voice="python3 ~/voice.py"' ~/.zshrc || echo 'alias voice="python3 ~/voice.py"' >> ~/.zshrc
echo "✅ Done! Open a new Terminal and type 'voice' to start."
