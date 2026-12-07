# Skills

[中文](#中文) · [English](#english)

## 中文

这是一个可复用 AI Agent skills 的公共仓库。每个 skill 都放在独立目录中，并以
`SKILL.md` 作为入口。

### Skill 索引

| Skill | 用途 |
|---|---|
| [`ios-questionnaire-automation`](ios-questionnaire-automation/SKILL.md) | 在 macOS 上通过 USB 操作已授权的 iPhone 问卷；包含浙里办案例、提交确认和离线演练。 |
| [`website-demo-video`](website-demo-video/SKILL.md) | 录制真实网站操作并制作带镜头、聚焦遮罩、旁白和字幕的动态讲解视频。 |

### 安装

克隆仓库：

```sh
git clone https://github.com/Allen-LPL/skills.git
```

将需要的 skill 复制或链接到你的 Agent skills 目录。例如：

```sh
mkdir -p ~/.agents/skills
ln -s "$(pwd)/skills/website-demo-video" ~/.agents/skills/website-demo-video
```

不同 Agent 工具使用的 skills 目录可能不同，请以对应工具的文档为准。

### `website-demo-video`

适用于以下工作：

- 从网址和页面清单制作网站演示视频；
- 修订已有录屏、SRT、配音、弹窗或片尾；
- 对齐真实操作、剪辑时间、旁白时长、字幕和聚焦遮罩；
- 对 MP4 与 SRT 交付件执行基础自动检查。

基础检查脚本需要 Python 3、`ffmpeg` 和 `ffprobe`：

```sh
python3 website-demo-video/scripts/verify.py "成片/演示.mp4" "成片/演示.srt"
```

脚本会检查视频轨、音频轨、字幕格式和时间范围，并完整解码首个视频轨与音频轨。
它不能替代人工画面检查或逐帧视觉质检。

## English

This public repository contains reusable skills for AI agents. Each skill lives
in its own directory and uses `SKILL.md` as its entry point.

### Skill catalog

| Skill | Purpose |
|---|---|
| [`ios-questionnaire-automation`](ios-questionnaire-automation/SKILL.md) | Operate authorized iPhone questionnaires over USB on macOS, with submission controls and an offline 浙里办 case study. |
| [`website-demo-video`](website-demo-video/SKILL.md) | Record real website interactions and produce narrated demos with camera moves, focus masks, voice-over, and subtitles. |

### Installation

Clone the repository:

```sh
git clone https://github.com/Allen-LPL/skills.git
```

Copy or link the skill you need into your agent's skills directory:

```sh
mkdir -p ~/.agents/skills
ln -s "$(pwd)/skills/website-demo-video" ~/.agents/skills/website-demo-video
```

Skill locations differ between agent tools. Follow the documentation for your
specific tool.

### `website-demo-video`

Use this skill to:

- create a website demo from URLs and a page list;
- revise an existing recording, SRT, voice-over, modal sequence, or closing;
- align real interactions, edits, narration, subtitles, and focus masks;
- run basic automated checks on MP4 and SRT deliverables.

The bundled verifier requires Python 3, `ffmpeg`, and `ffprobe`:

```sh
python3 website-demo-video/scripts/verify.py "output/demo.mp4" "output/demo.srt"
```

It checks video/audio streams, SRT structure and timing, then fully decodes the
first video and audio streams. It does not replace visual review or frame-level
quality control.

## License

[MIT](LICENSE)
