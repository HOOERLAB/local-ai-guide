**中文** | [English](README.en.md)

# 本地无审核 AI 全套指南

Local Uncensored AI on iPhone · 不联网 · 不审核 · 不用电脑

专属页面：https://hooerlab.github.io/local-ai-guide/ （页面实时读取本仓 `models.json` 渲染模型表）

> 更新方式（如实说明）：模型清单人工精选；下载量/更新时间由 `update_models.py` 从 Hugging Face 公开 API 刷新（`python3 update_models.py`），**不承诺自动周更**，需要时手动运行或自行挂 CI。清单数据更新于 2026-12-30（UTC+8）。

## ⚡ HOOERLAB 四仓矩阵

| 仓库 | 是什么 | 直达 |
|---|---|---|
| 🧩 **ai-zh-hub** | AI 中文技能活源（旗舰，全平台 Agent 技能 + 国产智能体频道） | [活目录](https://hooerlab.github.io/ai-zh-hub/) · [GitHub](https://github.com/HOOERLAB/ai-zh-hub) |
| 🧩 **muse-zh-hub** | Muse 中文技能活源（Muse 专区） | [活目录](https://hooerlab.github.io/muse-zh-hub/) · [GitHub](https://github.com/HOOERLAB/muse-zh-hub) |
| 📱 **zemo-lab** | 中文自签活源（505 个精选 App 每天验活） | [活目录](https://hooerlab.github.io/zemo-lab/) · [GitHub](https://github.com/HOOERLAB/zemo-lab) |
| 🤖 **local-ai-guide** | 本地无审核 AI 全套指南（本仓） | [活目录](https://hooerlab.github.io/local-ai-guide/) · [GitHub](https://github.com/HOOERLAB/local-ai-guide) |

## 一 · 选哪个

- **新手 / 只想一个 App 搞定：Off Grid AI。** 对话、生图、语音都在一个 App 里，模型在 App 内下载，不用自己找 GGUF 文件。缺点：模型选择受 App 内置清单限制。
- **想自己选模型 / 玩去审核大模型：PocketPal AI。** 它是 GGUF 播放器：你从 Hugging Face 下载 `.gguf` 文件导入，模型完全由你决定，这是本指南的主线。
- **只生图：Draw Things**（本地 Stable Diffusion / FLUX 类模型）；**只转文字：Whisper Notes**（离线语音转文字）。
- 按内存选模型大小：8GB 内存机型优先 3B–4B（Q4_K_M 约 2–2.5GB）；12GB 内存机型可上 7B–8B（Q4_K_M 约 4.7–5.5GB）。模型文件大小 ≠ 运行占用，上下文越长占用越高，闪退先减小模型或缩短上下文。

## 二 · 全球无审核模型（真实下载链）

量化统一选 **Q4_K_M**：体积、速度、质量的平衡点；Q8_0 更占内存，手机上收益不明显。注意别下官方原版 Qwen/Llama——官方版带拒绝行为，要下下表这类 abliterated（去审核）/ uncensored 微调版。

| 模型 | 参数 | Q4_K_M 大小 | HF 下载量 | 说明 |
|---|---|---|---|---|
| [Huihui-Qwen3-4B-abliterated-v2 (GGUF)](https://huggingface.co/mradermacher/Huihui-Qwen3-4B-abliterated-v2-GGUF) | 4B | 2.5 GB | 15,026 | 首选入门：快、中文好、去审核版。8GB 内存机型也能跑。 [直达下载 Q4_K_M](https://huggingface.co/mradermacher/Huihui-Qwen3-4B-abliterated-v2-GGUF/resolve/main/Huihui-Qwen3-4B-abliterated-v2.Q4_K_M.gguf) |
| [Huihui-Qwen3-8B-abliterated-v2 (GGUF)](https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF) | 8B | 5.49 GB | 7,840 | 更聪明，中文与推理明显强于 4B；建议 12GB 内存机型，生成时发热正常。 [直达下载 Q4_K_M](https://huggingface.co/ggufvault/Huihui-Qwen3-8B-abliterated-v2-GGUF/resolve/main/Huihui-Qwen3-8B-abliterated-v2-Q4_K_M.gguf) |
| [Dolphin3.0-Llama3.1-8B (GGUF)](https://huggingface.co/bartowski/Dolphin3.0-Llama3.1-8B-GGUF) | 8B | 4.92 GB | 60,938 | 老牌无审核微调，英文与角色扮演强，中文一般。 [直达下载 Q4_K_M](https://huggingface.co/bartowski/Dolphin3.0-Llama3.1-8B-GGUF/resolve/main/Dolphin3.0-Llama3.1-8B-Q4_K_M.gguf) |
| [Hermes-3-Llama-3.1-8B (GGUF)](https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B-GGUF) | 8B | 4.92 GB | 34,972 | 官方 GGUF，指令跟随与工具调用取向，拒绝较少但不是完全无审核。 [直达下载 Q4_K_M](https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B-GGUF/resolve/main/Hermes-3-Llama-3.1-8B.Q4_K_M.gguf) |
| [DeepSeek-R1-Distill-Qwen-7B-abliterated (GGUF)](https://huggingface.co/mradermacher/DeepSeek-R1-Distill-Qwen-7B-abliterated-GGUF) | 7B | 4.68 GB | 7,977 | 推理蒸馏去审核版，先想后答，速度慢于普通对话模型。 [直达下载 Q4_K_M](https://huggingface.co/mradermacher/DeepSeek-R1-Distill-Qwen-7B-abliterated-GGUF/resolve/main/DeepSeek-R1-Distill-Qwen-7B-abliterated.Q4_K_M.gguf) |
| [Llama-3.2-3B-Instruct-abliterated (GGUF)](https://huggingface.co/RichardErkhov/huihui-ai_-_Llama-3.2-3B-Instruct-abliterated-gguf) | 3B | 2.24 GB | 4,427 | 小而快，老机型/低内存兜底，中文弱于 Qwen3-4B。 [直达下载 Q4_K_M](https://huggingface.co/RichardErkhov/huihui-ai_-_Llama-3.2-3B-Instruct-abliterated-gguf/resolve/main/Llama-3.2-3B-Instruct-abliterated.Q4_K_M.gguf) |

下载量为 2026-12-30 用 `update_models.py` 从 Hugging Face 公开 API 实查；模型版权与许可归各原作者，使用前看模型页 License。

## 三 · 一步步安装（PocketPal 主线）

1. 在 App Store 安装 **PocketPal AI**（或先从 [zemo-lab 中文自签活源](https://hooerlab.github.io/zemo-lab/) 一键加源装容器工具）。
2. 在上表点「直达下载 Q4_K_M」，把 `.gguf` 文件下到 iPhone「文件」App（文件 2–5.5GB，建议 Wi-Fi + 插电）。
3. 打开 PocketPal → Models → 右下角 + → 从文件导入，选中刚下载的 `.gguf`；也可以在 App 内搜索 Hugging Face 仓库名在线下载，效果一样。
4. 导入后进模型设置：上下文长度新手先设 **4096**（够用且省内存），温度 0.7 左右；Qwen3 系模型注意它自带思考模式，长思考会明显变慢，日常聊天可在系统提示里要求简洁回答。
5. 第一次对话先测三句：中文问答、长文续写、你真正想问的那句。拒绝或答非所问，先确认下的是去审核版、且聊天模板选对（Qwen 用 ChatML，Llama/Dolphin/Hermes 用各自模板，PocketPal 一般自动识别）。
6. 全程可开飞行模式验证：本地模型断网照常回答，这就是和云端 AI 的本质区别——内容不出手机。

## 四 · 生图参数（Draw Things）

- 入门参数照抄：**832×1216、30 步、CFG 4**，采样器选 Euler a / DPM++ 2M Karras 一类，种子固定方便复现。
- 写实人像方向可用 LUSTIFY 一类写实微调模型；通用写实备选 Juggernaut XL Ragnarok。模型在 Draw Things 内下载，体积数 GB，预留空间。
- 出图慢先降分辨率或步数（20 步通常够看），别一上来拉满；发热明显时停一停，降频后速度只会更慢。
- 负面提示词写清不要的东西（多手指、变形、低清、水印），比堆正面词更有效。

## 五 · 视频与语音

- **Wan 2.2 本地视频**：手机端能跑但慢，一段几秒的视频可能要数分钟到更久，适合尝鲜不适合量产；先用低分辨率、少帧数试。
- **Whisper Notes 离线转文字**：录音/导入音频后本地转写，中文选较大的 Whisper 模型更准、更慢；会议、采访、语音备忘都适用，音频不出手机。
- 语音对话组合：Whisper 转文字 → 本地大模型回答 → 系统朗读，全链路离线。

## 六 · 避坑清单

- **别下官方 Qwen/Llama**：官方版会拒绝，要下 abliterated / uncensored 版（见第二章表）。
- **内存不够就闪退**：模型 + 上下文超过可用内存时 iOS 直接杀 App；先降一档参数（8B→4B）或把上下文降到 2048–4096。
- **发热降速**：连续生成发热正常，烫手就暂停散热；边充边跑发热叠加更明显。
- **只下 `.gguf` 单文件**：PocketPal 吃 GGUF，safetensors/bin 格式导入不了；下载页认准文件名带 `Q4_K_M.gguf`。
- **空间预留**：模型 2–5.5GB + 生图模型数 GB，手机至少留 15GB 空闲再开玩。
- **来源核对**：只从模型原作者/知名量化者（bartowski、mradermacher 等）的 Hugging Face 仓库下载，来路不明的网盘包不要装。

## 七 · 提示词模板（复制改名就能用）

**角色模板**
```text
你现在扮演「{角色名}」：{一句话身份与性格}。说话风格：{口语/冷淡/热情}。无论我问什么都保持角色，不要跳出角色解释自己是 AI。
```

**场景续写模板**
```text
下面是一个场景的开头，请接着往下写，保持人物口吻一致，每段不超过 150 字，写到我喊停为止：
{粘贴开头}
```

**实用助手模板**
```text
你是一个直接给答案的助手：先给结论，再给理由；不确定就明说不确定；不要说教，不要加免责声明。
问题：{你的问题}
```

## 八 · 常见问题

- **闪退**：减小模型（降参数或降量化 Q4_K_M→Q3_K_M）、缩短上下文、关后台 App 后重试。
- **慢**：降量化、缩短上下文、关思考模式（Qwen3）、散热；4B 明显快于 8B，日常聊天 4B 够用。
- **发热**：正常现象，暂停散热；不要边充边长时间生成。
- **回答还是拒绝**：多半下成了官方版，或聊天模板不对；换第二章的去审核版并核对模板。
- **中文变差**：Dolphin/Hermes 中文弱于 Qwen3 系；中文为主优先 Qwen3 去审核版。
- **导入失败**：确认文件是完整下载的 `.gguf`（大小与上表接近），不完整就删掉重下。

---

HOOERLAB · 2025 圣诞开张 · MIT License（见 [LICENSE](LICENSE)）
