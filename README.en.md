[中文](README.md) | **English**

# Local Uncensored AI: The Complete Guide

Local Uncensored AI on iPhone · offline · uncensored · no computer needed

Live page: https://hooerlab.github.io/local-ai-guide/ (the page renders the model table live from this repo's `models.json`)

> How updates work (honestly): the model list is hand-curated; download counts and timestamps are refreshed from the public Hugging Face API by `update_models.py` (`python3 update_models.py`). **No automatic weekly update is promised** — run it manually or wire it to your own CI. Data refreshed 2026-12-30 (UTC+8).

## ⚡ The HOOERLAB Matrix

| Repo | What it is | Links |
|---|---|---|
| 🧩 **ai-zh-hub** | Chinese AI skills live source (flagship, all agent platforms + domestic Chinese agents) | [Catalog](https://hooerlab.github.io/ai-zh-hub/) · [GitHub](https://github.com/HOOERLAB/ai-zh-hub) |
| 🧩 **muse-zh-hub** | Muse Chinese skills live source | [Catalog](https://hooerlab.github.io/muse-zh-hub/) · [GitHub](https://github.com/HOOERLAB/muse-zh-hub) |
| 📱 **zemo-lab** | Chinese sideloading live source (505 curated apps, checked daily) | [Catalog](https://hooerlab.github.io/zemo-lab/) · [GitHub](https://github.com/HOOERLAB/zemo-lab) |
| 🤖 **local-ai-guide** | Local uncensored AI guide (this repo) | [Guide](https://hooerlab.github.io/local-ai-guide/) · [GitHub](https://github.com/HOOERLAB/local-ai-guide) |

## 1 · Which one to pick

- **Beginners / one app for everything: Off Grid AI.** Chat, image gen and voice in one app, models downloaded in-app. Downside: you are limited to its built-in model list.
- **Pick your own models / uncensored LLMs: PocketPal AI.** It is a GGUF player: download a `.gguf` file from Hugging Face and import it — the model is entirely your choice. This guide follows this route.
- **Images only: Draw Things. Transcription only: Whisper Notes.**
- Size by RAM: 8GB-RAM phones → 3B–4B (Q4_K_M ≈ 2–2.5GB); 12GB-RAM phones → 7B–8B (Q4_K_M ≈ 4.7–5.5GB). Longer context = more RAM; crashes mean shrink the model or the context first.

## 2 · Global uncensored models (real download links)

Use **Q4_K_M** quantization: the balance point of size, speed and quality. Don't download official Qwen/Llama — they refuse; use the abliterated / uncensored fine-tunes below.

| Model | Params | Q4_K_M size | HF downloads | Notes |
|---|---|---|---|---|
| [Huihui-Qwen3-4B-abliterated-v2 (GGUF)](https://huggingface.co/mradermacher/Huihui-Qwen3-4B-abliterated-v2-GGUF) | 4B | 2.5 GB | 15,026 | Best starter: fast, strong Chinese, abliterated. Runs on 8GB-RAM phones. [Download Q4_K_M](https://huggingface.co/mradermacher/Huihui-Qwen3-4B-abliterated-v2-GGUF/resolve/main/Huihui-Qwen3-4B-abliterated-v2.Q4_K_M.gguf) |
| [Huihui-Qwen3-8B-abliterated-v2 (GGUF)](https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF) | 8B | 5.49 GB | 7,840 | Smarter than 4B in Chinese and reasoning; best on 12GB-RAM phones, expect heat. [Download Q4_K_M](https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF/resolve/main/Huihui-Qwen3-8B-abliterated-v2-Q4_K_M.gguf) |
| [Dolphin3.0-Llama3.1-8B (GGUF)](https://huggingface.co/bartowski/Dolphin3.0-Llama3.1-8B-GGUF) | 8B | 4.92 GB | 60,938 | Classic uncensored fine-tune; strong English/roleplay, weaker Chinese. [Download Q4_K_M](https://huggingface.co/bartowski/Dolphin3.0-Llama3.1-8B-GGUF/resolve/main/Dolphin3.0-Llama3.1-8B-Q4_K_M.gguf) |
| [Hermes-3-Llama-3.1-8B (GGUF)](https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B-GGUF) | 8B | 4.92 GB | 34,972 | Official GGUF; instruction/tool-use oriented, fewer refusals but not fully uncensored. [Download Q4_K_M](https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B-GGUF/resolve/main/Hermes-3-Llama-3.1-8B.Q4_K_M.gguf) |
| [DeepSeek-R1-Distill-Qwen-7B-abliterated (GGUF)](https://huggingface.co/mradermacher/DeepSeek-R1-Distill-Qwen-7B-abliterated-GGUF) | 7B | 4.68 GB | 7,977 | Reasoning distill, abliterated; thinks before answering, slower than chat models. [Download Q4_K_M](https://huggingface.co/mradermacher/DeepSeek-R1-Distill-Qwen-7B-abliterated-GGUF/resolve/main/DeepSeek-R1-Distill-Qwen-7B-abliterated.Q4_K_M.gguf) |
| [Llama-3.2-3B-Instruct-abliterated (GGUF)](https://huggingface.co/RichardErkhov/huihui-ai_-_Llama-3.2-3B-Instruct-abliterated-gguf) | 3B | 2.24 GB | 4,427 | Small and fast fallback for older phones; weaker Chinese than Qwen3-4B. [Download Q4_K_M](https://huggingface.co/RichardErkhov/huihui-ai_-_Llama-3.2-3B-Instruct-abliterated-gguf/resolve/main/Llama-3.2-3B-Instruct-abliterated.Q4_K_M.gguf) |

Download counts checked 2026-12-30 via the public Hugging Face API (`update_models.py`). Licenses belong to each model author — check the model page.

## 3 · Step-by-step install (PocketPal route)

1. Install **PocketPal AI** from the App Store (or add the [zemo-lab sideloading source](https://hooerlab.github.io/zemo-lab/) first).
2. Tap "Download Q4_K_M" above and save the `.gguf` file to the Files app (2–5.5GB — use Wi-Fi and plug in).
3. PocketPal → Models → + → import from file and pick the `.gguf`; or search the Hugging Face repo inside the app and download there.
4. Model settings: start with **4096** context (enough, saves RAM), temperature ≈ 0.7. Qwen3 models think before answering, which is slow — ask for concise replies in the system prompt for daily chat.
5. First test: a Chinese Q&A, a long continuation, and the question you actually care about. Refusals usually mean you grabbed the official build or the wrong chat template (Qwen = ChatML; PocketPal normally auto-detects).
6. Verify offline: turn on airplane mode — a local model keeps answering. Nothing leaves your phone.

## 4 · Image generation settings (Draw Things)

- Starter settings: **832×1216, 30 steps, CFG 4**, Euler a / DPM++ 2M Karras sampler, fixed seed for reproducibility.
- Realistic portraits: LUSTIFY-style realistic fine-tunes; Juggernaut XL Ragnarok as a general realistic fallback. Models download inside Draw Things (several GB).
- Slow? Lower resolution or steps first (20 steps is usually fine). Stop and cool down when hot — throttling only makes it slower.
- A clear negative prompt (extra fingers, deformity, low-res, watermark) beats stacking positive words.

## 5 · Video & voice

- **Wan 2.2 local video**: runs on phone but slowly — seconds of video can take minutes. Taste it, don't mass-produce. Start low-res, few frames.
- **Whisper Notes**: offline transcription; bigger Whisper models are more accurate and slower. Audio never leaves the phone.
- Full offline voice loop: Whisper → local LLM → system text-to-speech.

## 6 · Pitfalls

- **Don't download official Qwen/Llama** — they refuse. Use abliterated / uncensored builds (chapter 2).
- **Low RAM = crashes**: iOS kills the app when model + context exceed memory. Drop a size (8B→4B) or context to 2048–4096.
- **Heat throttling** is normal; pause to cool down, avoid long generation while charging.
- **GGUF only**: PocketPal cannot import safetensors/bin. Look for `Q4_K_M.gguf` in the filename.
- **Keep ≥15GB free** before installing models + image models.
- **Check the source**: only download from the author or well-known quantizers (bartowski, mradermacher) on Hugging Face.

## 7 · Prompt templates

**Role**
```text
You are now "{character}": {one-line identity and personality}. Speaking style: {casual/cold/warm}. Stay in character whatever I ask; never break character to explain you are an AI.
```

**Scene continuation**
```text
Here is the opening of a scene. Continue it, keep each character's voice consistent, max 150 words per paragraph, until I say stop:
{paste opening}
```

**Direct assistant**
```text
You are an assistant who answers directly: conclusion first, then reasons; say so when unsure; no preaching, no disclaimers.
Question: {your question}
```

## 8 · FAQ

- **Crashes**: smaller model / lower quant (Q4_K_M→Q3_K_M), shorter context, close background apps.
- **Slow**: lower quant, shorter context, disable Qwen3 thinking, cool down. 4B is much faster than 8B and enough for daily chat.
- **Heat**: normal; pause to cool, don't generate for long while charging.
- **Still refusing**: you probably downloaded the official build or the template is wrong — switch to chapter 2 builds.
- **Weak Chinese**: Dolphin/Hermes are weaker in Chinese than Qwen3 — prefer abliterated Qwen3 for Chinese.
- **Import fails**: check the `.gguf` downloaded completely (size close to the table); delete and re-download if not.

---

HOOERLAB · opened Christmas 2025 · MIT License (see [LICENSE](LICENSE))
