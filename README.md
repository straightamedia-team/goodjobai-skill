# Good jobAI Short Video Editor Skill

[繁體中文](#繁體中文) · [English](#english)

## 繁體中文

這是一套給 Codex 使用的直式短影音剪輯 Skill，涵蓋內容分析、剪輯藍圖、A-roll／B-roll 編排、雙語字幕、視覺提示、配樂、封面與交付前 QA。

公開版不包含任何音樂或字型檔。使用前請自行提供合法取得、允許用於成品的素材；設定檔只保留在你的電腦，不會進入 Git。

### 安裝

```bash
git clone https://github.com/straightamedia-team/goodjobai-skill.git
cd goodjobai-skill
mkdir -p ~/.codex/skills
ln -s "$PWD/skills/goodjobai-short-video-editor" ~/.codex/skills/goodjobai-short-video-editor
```

若目標位置已存在，請先確認它不是另一份仍在使用的 Skill，再自行移除或改名；不要直接覆寫不明目錄。

### 第一次設定音樂與字型

```bash
cp skills/goodjobai-short-video-editor/user-assets.example.yaml \
  skills/goodjobai-short-video-editor/user-assets.local.yaml
```

打開 `user-assets.local.yaml`，填入你電腦上的絕對路徑並確認授權。可以設定 1–3 首音樂，分別用於開場、中段與結尾。請勿把音樂或字型複製進這個 repository。

設定檔已被 `.gitignore` 排除。Skill 每次執行前都會檢查檔案是否存在及 `license_confirmed` 是否為 `true`；缺少設定時，它會先請你補齊或明確選擇無配樂／系統字型模式。

### 使用範例

```text
Use $goodjobai-short-video-editor to analyze and edit this vertical talking-head video.
```

你也可以指定腳本、A-roll、B-roll、參考影片、封面文字及想修改的時間碼。Skill 會先建立剪輯藍圖，再依核准內容執行與驗收。

### 更新

```bash
git pull --ff-only
```

`user-assets.local.yaml` 不會被更新覆蓋。若範例設定增加新欄位，請自行把欄位補進本機設定。

### 素材與授權

- 這個 repository 不授權任何第三方音樂或字型。
- 你必須確認自己的素材授權允許目標用途。
- MIT License 只適用於本 repository 內的程式、Skill 指令與範本，不會替你取得外部素材的權利。
- 不要提交 `user-assets.local.yaml`、音樂、字型、API keys 或其他私人檔案。

## English

This Codex skill covers the complete workflow for vertical short-form video: content analysis, editing blueprints, A-roll and B-roll direction, bilingual subtitles, visual callouts, music, covers, and release QA.

The public repository includes no music or font binaries. Before use, provide your own properly licensed assets through a local configuration file that Git ignores.

### Install

```bash
git clone https://github.com/straightamedia-team/goodjobai-skill.git
cd goodjobai-skill
mkdir -p ~/.codex/skills
ln -s "$PWD/skills/goodjobai-short-video-editor" ~/.codex/skills/goodjobai-short-video-editor
```

If the destination already exists, verify what it contains before removing or renaming it. Do not overwrite an unknown skill directory.

### Configure music and fonts

```bash
cp skills/goodjobai-short-video-editor/user-assets.example.yaml \
  skills/goodjobai-short-video-editor/user-assets.local.yaml
```

Edit `user-assets.local.yaml`, add absolute local paths, and confirm that you have the required rights. Configure one to three tracks for the opening, middle, and ending. Do not copy music or font files into this repository.

The local configuration is ignored by Git. Before every edit, the skill checks that each path exists and that `license_confirmed` is `true`. Missing setup must be resolved, or the user must explicitly choose music-free or system-font mode.

### Example

```text
Use $goodjobai-short-video-editor to analyze and edit this vertical talking-head video.
```

You may also provide a script, A-roll, B-roll, reference films, cover text, and timecoded revision notes. The skill creates an editing blueprint before execution and release QA.

### Update

```bash
git pull --ff-only
```

Updates do not overwrite `user-assets.local.yaml`. If the example schema gains a field, add that field to your local configuration manually.

### Asset licensing

- This repository grants no rights to third-party music or fonts.
- You are responsible for confirming that your assets are licensed for the intended output.
- The MIT License covers only the code, skill instructions, and templates committed here.
- Never commit `user-assets.local.yaml`, music, fonts, API keys, or private files.
