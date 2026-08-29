# Agent Speak Skill (語音回答技能與設定包)

本倉庫包含了讓 AI Agent 支援「用語音回答我」的核心技能檔與全域設定規範。

## 📂 專案結構

* **`SKILL.md`**：AI Agent 的 `agent-speak` 技能說明書，定義了觸發時機與文字處理規範。
* **`speak_and_play.py`**：語音合成與播放腳本。使用 `edge-tts` 調用微軟雲端語音合成，並透過 PowerShell `MediaPlayer` 於背景播放音訊。
* **`AI_Agent_全域設定規範.md`**：跨 Agent 的全域設定指引（含 Edge-TTS 安裝、語音播放腳本、多 Agent 藉由 Chezmoi 自動同步的規範）。
* **`requirements.txt`**：Python 依賴套件（`edge-tts`）。

## ⚙️ 安裝與使用

1. 安裝套件：
   ```bash
   pip install -r requirements.txt
   ```
2. 手動測試語音播放：
   ```bash
   python speak_and_play.py "測試語音回答功能是否正常。"
   ```
3. 若要配置到 AI Agent，請閱讀 `AI_Agent_全域設定規範.md` 並將語音播放規則加入您的 Agent 設定檔中。
