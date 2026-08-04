# PR Review Lab Starter

這是 LangChain + GitHub MCP + LangGraph 課程的練習專案。

請先按 **Use this template** 建立屬於自己的 repository，再從 `main` 開一條 `exercise/...` 分支，完成一個任務並開 PR。PR 建立後，回到本機的 `langchain-mcp-langgraph-demo/` 專案執行審查 Agent。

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
