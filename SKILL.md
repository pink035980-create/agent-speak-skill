---
name: agent-speak
description: 讓 AI Agent 能夠用語音回答使用者，使用免費的 Edge-TTS 與 PowerShell 播放音訊。
---

# Agent 技能：語音回覆 (agent-speak)

本檔案定義了 AI Agent 的 `agent-speak` 技能規格。當使用者要求用語音回答時，Agent 應呼叫本技能。

## 🎯 運作規範

1. **觸發時機**：使用者明確要求「用語音回答」、「唸出來」、「讀給我聽」、「用紙音回答我」等。
2. **執行動作**：
   - 提取需要回答的核心內容，精簡撰寫成口語化講稿（字數限制在 100 至 250 字之間，避免括號、表情符號、程式碼等不適合朗讀的符號）。
   - 呼叫 python 腳本執行合成與播放：
     ```bash
     python speak_and_play.py "<您的講稿內容>"
     ```
3. **回報格式**：音訊播放結束後，Agent 在聊天對話中僅回報「語音已播放。」，不要重複講稿文字內容。

## 🛠️ 環境依賴

* Python 3.12+
* `pip install edge-tts`
* Windows 作業系統 (使用內建 PowerShell MediaPlayer 播放)
