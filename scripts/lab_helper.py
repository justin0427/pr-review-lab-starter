"""課堂實作輔助工具：清空指定檔案、檢查每個階段、啟動完整流程。"""

from __future__ import annotations

import argparse
import asyncio
import importlib
import os
from pathlib import Path
import subprocess
import sys
from collections.abc import Callable


ROOT = Path(__file__).resolve().parent.parent
# 腳本從 scripts/ 執行時，先把專案根目錄加入 import 路徑，才能讀到 src/。
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
AGENT_FILES = (
    "main.py",
    "src/config.py",
    "src/state.py",
    "src/github_agent.py",
    "src/nodes.py",
    "src/workflow.py",
)


def ok(message: str) -> None:
    print(f"✅ {message}")


def fail(stage: str, error: Exception) -> None:
    print(f"❌ {stage} 尚未通過：{error}")
    print("   請確認目前檔案是否已完整貼上，並檢查本階段上方的程式碼區塊。")
    raise SystemExit(1)


def check_tests() -> None:
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests"],
        cwd=ROOT,
        check=False,
    )
    if result.returncode != 0:
        raise RuntimeError("單元測試失敗")
    ok("calculate_total 測試通過")


def check_setup() -> None:
    for package in ("langchain", "langgraph", "dotenv"):
        importlib.import_module(package)
    ok("Python 套件已安裝")


def check_env() -> None:
    env_file = ROOT / ".env"
    if not env_file.is_file():
        raise RuntimeError("找不到 .env；請先由 .env.example 複製建立")

    from dotenv import load_dotenv

    load_dotenv(env_file, override=True)
    if not os.environ.get("LLM_MODEL"):
        raise RuntimeError("LLM_MODEL 尚未設定")
    if not os.environ.get("GITHUB_TOKEN", "").startswith("github_pat_"):
        raise RuntimeError("GITHUB_TOKEN 尚未填入 fine-grained PAT")
    # 不印出 Token，只說明檢查結果。
    ok(".env 已設定完成")


def import_module(module_name: str, message: str) -> None:
    importlib.import_module(module_name)
    ok(message)


def check_syntax(relative_path: str) -> None:
    """只檢查語法，不建立 __pycache__，避免教室電腦的權限問題。"""
    path = ROOT / relative_path
    compile(path.read_text(encoding="utf-8"), str(path), "exec")


def check_config() -> None:
    import_module("src.config", "config.py 可以被匯入")


def check_state() -> None:
    import_module("src.state", "PullRequestState 可以被匯入")


def check_mcp() -> None:
    from src.github_agent import build_evidence_agent

    # 只讀 GitHub MCP；成功時會列出工具，但不會寫入 GitHub。
    asyncio.run(build_evidence_agent())
    ok("外部 GitHub MCP 連線成功")


def check_nodes() -> None:
    check_syntax("src/nodes.py")
    import_module("src.nodes", "nodes.py 語法與匯入檢查通過")


def check_workflow() -> None:
    check_syntax("src/workflow.py")
    from src.workflow import build_workflow

    build_workflow()
    ok("LangGraph 工作流編譯成功")


def check_main() -> None:
    check_syntax("main.py")
    ok("main.py 語法檢查通過")


CHECKS: dict[str, tuple[str, Callable[[], None]]] = {
    "tests": ("小程式測試", check_tests),
    "setup": ("Python 套件", check_setup),
    "env": (".env", check_env),
    "config": ("config.py", check_config),
    "state": ("State", check_state),
    "mcp": ("外部 GitHub MCP", check_mcp),
    "nodes": ("審查 Node", check_nodes),
    "workflow": ("LangGraph 工作流", check_workflow),
    "main": ("main.py", check_main),
}


def reset_agent_files(confirmed: bool) -> None:
    if not confirmed:
        raise RuntimeError("此操作會清空 Agent 檔案；請加上 --yes 確認")
    for relative_path in AGENT_FILES:
        (ROOT / relative_path).write_text("", encoding="utf-8")
    ok("已清空 6 個 Agent 檔案；現在可依文章順序貼回程式碼")


def run_checks(stage: str) -> None:
    names = tuple(CHECKS) if stage == "all" else (stage,)
    for name in names:
        label, checker = CHECKS[name]
        try:
            checker()
        except Exception as error:  # 顯示學生可直接理解的階段與錯誤。
            fail(label, error)


def run_workflow(repo: str, pull_number: int) -> None:
    command = [sys.executable, "main.py", "--repo", repo, "--pr", str(pull_number)]
    raise SystemExit(subprocess.run(command, cwd=ROOT, check=False).returncode)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="LangChain + MCP + LangGraph 課堂實作助手")
    subparsers = parser.add_subparsers(dest="command", required=True)

    reset = subparsers.add_parser("reset", help="清空六個 Agent 檔案，準備跟著課堂實作")
    reset.add_argument("--yes", action="store_true", help="確認清空檔案內容")

    check = subparsers.add_parser("check", help="檢查目前實作階段")
    check.add_argument("stage", choices=(*CHECKS, "all"))

    run = subparsers.add_parser("run", help="執行完整 PR 審查工作流")
    run.add_argument("--repo", required=True, help="GitHub repository，格式為 OWNER/REPO")
    run.add_argument("--pr", required=True, type=int, help="Pull Request 編號")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.command == "reset":
        try:
            reset_agent_files(args.yes)
        except RuntimeError as error:
            fail("清空檔案", error)
    elif args.command == "check":
        run_checks(args.stage)
    else:
        run_workflow(args.repo, args.pr)


if __name__ == "__main__":
    main()
