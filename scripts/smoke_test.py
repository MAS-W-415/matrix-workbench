#!/usr/bin/env python3
"""Optional browser smoke test for 矩阵操作台.

Requires Playwright + Chromium (dev-only, not needed to use the page):

    python3 -m pip install playwright
    python3 -m playwright install chromium
    python3 scripts/smoke_test.py
"""

from __future__ import annotations

import http.server
import socketserver
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODES = [
    "变换", "数乘", "幂", "加法", "复合",
    "转置", "逆", "行列式", "特征分解", "SVD",
]


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def log_message(self, fmt, *args):
        pass


def check(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)
    print(f"ok  {message}")


def main() -> int:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print(
            "缺少 Playwright。请先运行：\n"
            "  python3 -m pip install playwright\n"
            "  python3 -m playwright install chromium",
            file=sys.stderr,
        )
        return 2

    with socketserver.TCPServer(("127.0.0.1", 0), QuietHandler) as httpd:
        port = httpd.server_address[1]
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        base = f"http://127.0.0.1:{port}/"
        print(f"serving {ROOT} at {base}")

        try:
            with sync_playwright() as p:
                browser = p.chromium.launch()
                context = browser.new_context(
                    viewport={"width": 1440, "height": 1000},
                    accept_downloads=True,
                )
                context.grant_permissions(
                    ["clipboard-read", "clipboard-write"],
                    origin=base.rstrip("/"),
                )
                page = context.new_page()
                errors: list[str] = []
                page.on("pageerror", lambda exc: errors.append(str(exc)))
                page.on(
                    "console",
                    lambda msg: errors.append(msg.text) if msg.type == "error" else None,
                )

                page.goto(base)
                page.wait_for_timeout(900)

                check("Matrix Workbench" in page.title(), "页面标题包含 Matrix Workbench")
                check(
                    page.eval_on_selector_all(".op-btn", "els => els.length") == 10,
                    "渲染 10 个运算模式",
                )
                check(page.inner_text("#roDet") == "0.94", "默认 det A = 0.94")

                for index, name in enumerate(MODES):
                    page.locator(".op-btn").nth(index).click()
                    page.wait_for_timeout(80)
                    check(page.inner_text("#modeTitle") == name, f"模式 {index + 1}: {name}")

                page.keyboard.press("9")
                page.wait_for_timeout(120)
                check(page.inner_text("#modeTitle") == "特征分解", "键盘 9 切换到特征分解")
                check("mode=eigen" in page.url, "URL hash 同步当前模式")

                page.keyboard.press("?")
                page.wait_for_timeout(120)
                check(page.eval_on_selector("#helpDialog", "d => d.open"), "? 打开快捷键帮助")
                page.keyboard.press("Escape")
                page.wait_for_timeout(120)
                check(not page.eval_on_selector("#helpDialog", "d => d.open"), "Esc 关闭帮助")

                page.locator("label.toggle").filter(has_text="网格").click()
                page.wait_for_timeout(120)
                check("grid" not in page.evaluate("location.hash"), "图层开关写入分享链接")

                shared = page.evaluate("location.href")
                page.goto(shared)
                page.wait_for_timeout(700)
                check(page.inner_text("#modeTitle") == "特征分解", "分享链接还原运算模式")
                check(not page.is_checked("#tGrid"), "分享链接还原图层开关")

                page.evaluate("location.hash = '#mode=svd'")
                page.wait_for_timeout(200)
                check(page.inner_text("#modeTitle") == "SVD", "地址栏 hash 变化即时恢复")

                page.locator("#shareBtn").click()
                page.wait_for_timeout(250)
                check("链接已复制" in page.inner_text("#toast"), "分享按钮复制链接")

                with page.expect_download(timeout=5000) as download_info:
                    page.locator("#exportBtn").click()
                download = download_info.value
                check(
                    download.suggested_filename.startswith("matrix-workbench-")
                    and download.suggested_filename.endswith(".png"),
                    "导出 PNG 文件名正确",
                )

                page.set_viewport_size({"width": 390, "height": 844})
                page.wait_for_timeout(300)
                width = page.evaluate("document.documentElement.scrollWidth")
                inner = page.evaluate("window.innerWidth")
                check(width <= inner, "390px 宽度下没有横向滚动")

                check(not errors, f"控制台无 error（实际：{errors}）")
                browser.close()
        finally:
            httpd.shutdown()
            thread.join(timeout=2)

    print("\n全部通过。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
