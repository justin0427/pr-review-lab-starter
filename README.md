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

## 任務

從下列選一題完成：

1. **輸入驗證**：`calculate_total()` 遇到負數價格、負數數量，或不在 `0` 到 `100` 之間的折扣時，應丟出 `ValueError`。
2. **測試覆蓋**：為輸入驗證與無折扣／有折扣情境補上測試。
3. **可讀性**：改善函式名稱、型別註記或錯誤訊息，但不能改掉原本正常計算的行為。

## 執行測試

```bash
# 執行位置：你的 pr-review-lab-你的名字/ 專案根目錄
python3 -m unittest discover -s tests
```

這份 starter 預設使用本機測試；如果課堂另外提供 GitHub Actions workflow，PR 頁面也會顯示 CI 結果。
