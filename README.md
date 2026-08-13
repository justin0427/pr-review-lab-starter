# PR Review Lab Starter

這是 LangChain + GitHub MCP + LangGraph 課程的完整練習專案。

專案已經放好所有會用到的 Python 檔案。你不需要自己建立 `src/` 資料夾或空白 `.py` 檔；跟著課程文章覆蓋指定檔案即可。

## 課堂同步實作：使用教學助手腳本

老師帶著實作 Agent 時，請在**專案根目錄**使用 `scripts/lab_helper.py`。它可以清空既有 Agent 檔案，也可以在每一階段檢查有沒有漏貼或貼錯位置。

```bash
# macOS / Linux
python3 scripts/lab_helper.py reset --yes

# Windows PowerShell
python scripts/lab_helper.py reset --yes
```

> 注意：`reset --yes` 會清除六個 Agent 檔案目前的內容。只在老師宣布「現在開始實作 Agent」時執行一次；執行後先不要關掉文章。

每完成一段，就執行文章提供的 `check` 指令。例如完成 `src/state.py` 後：

```bash
# macOS / Linux
python3 scripts/lab_helper.py check state

# Windows PowerShell
python scripts/lab_helper.py check state
```

開始貼程式前可先檢查專案位置；完成 `.env` 後一定要檢查 Ollama。最後執行 `run` 前，也可以一次跑完預檢。

```bash
# macOS / Linux
python3 scripts/lab_helper.py check paths
python3 scripts/lab_helper.py check ollama
python3 scripts/lab_helper.py check preflight

# Windows PowerShell
python scripts/lab_helper.py check paths
python scripts/lab_helper.py check ollama
python scripts/lab_helper.py check preflight
```

如果 checkpoint 顯示程式碼漏貼、貼錯位置或語法錯誤，可用標準版本直接修復指定階段：

```bash
# macOS / Linux：修復 src/nodes.py，再重新檢查
python3 scripts/lab_helper.py repair nodes --yes
python3 scripts/lab_helper.py check nodes

# Windows PowerShell：修復 src/nodes.py，再重新檢查
python scripts/lab_helper.py repair nodes --yes
python scripts/lab_helper.py check nodes
```

可修復的階段是 `config`、`state`、`mcp`、`nodes`、`workflow`、`main`；若整段 Agent 都亂掉，可用 `repair all --yes`。修復會覆蓋該 Agent 檔案，**不會**修改學生的 `app/`、測試、PR 或 GitHub 資料。

`.env`、沒有安裝套件、GitHub Token 權限、網路、Ollama 未啟動／模型沒下載，以及單元測試失敗屬於環境或作業內容問題；腳本會說明原因，但不會擅自改掉設定或學生的 PR 程式。

常見報錯的第一步如下：

| 腳本訊息 | 先做什麼？ |
| --- | --- |
| `找不到套件` | 啟用虛擬環境後執行 `pip install -r requirements.txt`。 |
| `專案路徑或檔案不完整` | 確認是從 Template 建立的專案；Agent 檔案遺失可用 `repair all --yes`。 |
| `Ollama 伺服器連不上` | 開啟 Ollama App，或在另一個終端機執行 `ollama serve`。 |
| `Ollama 找不到 LLM_MODEL` | 執行 `ollama pull <LLM_MODEL>`，並核對 `.env`。 |
| `GitHub MCP 設定或網路有問題` | 檢查 PAT 權限、`.env` 的 Token、MCP URL 與網路。 |

請先按 **Use this template** 建立屬於自己的 repository，再從 `main` 開一條 `exercise/...` 分支，完成一個任務並開 PR。PR 建立後，直接在這個專案根目錄執行審查 Agent。

```bash
# 執行位置：你的 pr-review-lab-你的名字/ 專案根目錄
git switch -c exercise/add-input-validation
# 修改 app/price_calculator.py 與 tests/test_price_calculator.py
python3 -m unittest discover -s tests
git add .
git commit -m "feat: validate calculator input"
git push -u origin exercise/add-input-validation
```

接著到 GitHub 按 **Compare & pull request**，把 `exercise/add-input-validation` 合回你自己的 `main`。不要對課堂原始 repository 開 PR。

## 本次練習要改什麼？

這次不需要自己設計解法，也不用從多個題目中選。請直接依課程文章提供的完整程式碼，覆蓋這兩個檔案：

1. `app/price_calculator.py`：補上負數價格、負數數量與錯誤折扣的輸入驗證。
2. `tests/test_price_calculator.py`：加入對應的三個驗證測試。

程式碼在課程文章的「第三步：直接覆蓋指定檔案的內容」。貼上後執行測試、建立 PR，最後讓 PR Review Agent 審查即可。

## 執行測試

```bash
# 執行位置：你的 pr-review-lab-你的名字/ 專案根目錄
python3 -m unittest discover -s tests
```

GitHub Actions 也會在每次 push 與 pull request 時執行同一組測試。

## 專案結構

```text
pr-review-lab-你的名字/
├── app/                         # 你要修改、建立 PR 的小程式
│   ├── __init__.py
│   └── price_calculator.py
├── src/                         # 已完成的 PR Review Agent
│   ├── __init__.py
│   ├── config.py
│   ├── github_agent.py
│   ├── nodes.py
│   ├── state.py
│   └── workflow.py
├── tests/
│   └── test_price_calculator.py
├── .env.example                 # 複製成 .env 後填入模型與 GitHub Token
├── main.py                      # 執行 Agent 的入口
├── scripts/lab_helper.py        # 清空檔案、階段檢查與完整執行的教學助手
└── requirements.txt
```

`app/` 是這次會被審查的目標；`src/` 是已經接好 LangChain、外部 GitHub MCP 與 LangGraph 的 Agent。建立 PR 後，依課程文章設定 `.env`，再執行：

```bash
# 執行位置：pr-review-lab-你的名字/ 專案根目錄
python3 scripts/lab_helper.py run --repo OWNER/REPO --pr PR_NUMBER
```
