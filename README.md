# PR Review Lab Starter

這是 LangChain + GitHub MCP + LangGraph 課程的完整練習專案。

專案已經放好所有會用到的 Python 檔案。你不需要自己建立 `src/` 資料夾或空白 `.py` 檔；跟著課程文章覆蓋指定檔案即可。

## 課堂同步實作：先清空 Agent 檔案

老師帶著實作 Agent 時，請在**專案根目錄**執行下面一段。它只會清空檔案內容，不會刪除 `src/` 或檔案本身；所以你可以直接打開既有檔案，跟著文章一段段貼回程式碼。

```bash
# 執行位置：pr-review-lab-你的名字/ 專案根目錄（macOS／Linux）
for file in main.py src/config.py src/state.py src/github_agent.py src/nodes.py src/workflow.py; do
  : > "$file"
done
```

> 注意：這個指令會刪除上述六個檔案目前的內容。只在老師宣布「現在開始實作 Agent」時執行一次；執行後先不要關掉文章。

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
└── requirements.txt
```

`app/` 是這次會被審查的目標；`src/` 是已經接好 LangChain、外部 GitHub MCP 與 LangGraph 的 Agent。建立 PR 後，依課程文章設定 `.env`，再執行：

```bash
# 執行位置：pr-review-lab-你的名字/ 專案根目錄
python3 main.py --repo OWNER/REPO --pr PR_NUMBER
```
