#!/usr/bin/env python3
import os, datetime, subprocess, numpy as np
os.environ["HF_HUB_OFFLINE"] = "1"
import mlx_whisper

def run_deepseek(prompt_text):
    p = subprocess.Popen(["ollama", "run", "deepseek-r1:7b", prompt_text], stdout=subprocess.PIPE, text=True)
    full = "".join(print(line, end="", flush=True) or line for line in p.stdout)
    p.wait()
    res = full.split("...done thinking.")[-1].strip().strip('"')
    line = "\033[97m" + "━" * 60 + "\033[0m"
    print(f"\n{line}\n{res}\n{line}\n")
    return res

f = input("🎙️  Drag audio/video file here & press Enter: ").strip().strip("\x27\"").replace("\\ ", " ")
print("⏳ Listening with Whisper...")
subprocess.run(["afconvert", "-f", "caff", "-d", "LEI16@16000", "-c", "1", f, "/tmp/w.caf"], check=True)
d = open("/tmp/w.caf", "rb").read()
audio = np.frombuffer(d[d.find(b"data")+12:], dtype=np.int16).astype(np.float32) / 32768.0
txt = mlx_whisper.transcribe(audio, path_or_hf_repo="mlx-community/whisper-large-v3-turbo")["text"].strip()

print("\n🧠 Polishing with DeepSeek...\n")
orig = run_deepseek("Fix spelling, punctuation, and grammar in this voice transcript in clear English without changing the meaning. Output ONLY the final text with no intro or quotes:\n\n" + txt)
clean = orig

subprocess.run(["pbcopy"], input=clean, text=True)
print("✅ Copied clean text to clipboard! Just press Command + V anywhere.")

while True:
    choice = input("\n✨ Next? [s] Summary  [a] Tasks  [e] Email  [w] WhatsApp  [n] Notes  [c] Custom  [r] Reset  [f] Save  [q/Enter] Exit: ").strip().lower()
    if not choice or choice == "q":
        break
    if choice == "r":
        clean = orig
        subprocess.run(["pbcopy"], input=clean, text=True)
        line = "\033[97m" + "━" * 60 + "\033[0m"
        print(f"\n↩️  Reset to original:\n\n{line}\n{clean}\n{line}\n\n✅ Copied to clipboard!")
        continue
    if choice == "f":
        folder = os.path.expanduser("~/Desktop/VoiceNotes")
        os.makedirs(folder, exist_ok=True)
        fname = f"note_{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.txt"
        open(os.path.join(folder, fname), "w").write(clean)
        print(f"💾 Saved to Desktop/VoiceNotes/{fname}!")
        continue
    prompts = {
        "s": "Summarize this in clear English using crisp bullet points (output ONLY the bullets):\n\n",
        "a": "Extract all action items, tasks, and deadlines in clear English as a checklist (output ONLY the checklist):\n\n",
        "e": "Rewrite this in clear English as a polite, professional email (output ONLY the email):\n\n",
        "w": "Rewrite this in clear, natural English as a concise WhatsApp message (output ONLY the message):\n\n",
        "n": "Organize this into structured English study/meeting notes with clear headings and bullet points (output ONLY the notes):\n\n"
    }
    prompt = prompts.get(choice) or (f"Follow this exact instruction in clear English ({input('💬 What should DeepSeek do with it? ')}). Output ONLY the final result:\n\n" if choice == "c" else None)
    if prompt:
        clean = run_deepseek(prompt + clean)
        subprocess.run(["pbcopy"], input=clean, text=True)
        print("✅ Updated & copied to clipboard!")
