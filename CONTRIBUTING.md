# 贡献指南

感谢你愿意改进矩阵操作台。这个项目的目标很小：**一个打开就能用的 2×2 矩阵实验台**。请优先保持它轻、快、可读。

## 本地运行

```bash
python3 -m http.server 8899
# http://127.0.0.1:8899/
```

修改 `index.html` 后直接刷新浏览器，没有构建步骤。

## 提交前检查

1. **10 个运算模式**都能切换，代数面板、画布、读数同步更新。
2. 桌面 1440px 和手机 390px 宽度下没有横向滚动，画布没有溢出。
3. 浏览器控制台没有 `error`。
4. 分享链接能还原矩阵、向量、模式和图层；导出 PNG 能下载。
5. 键盘 `1–0`、`R`、`Space`、`S`、`E`、`?` 仍然有效。
6. 页面在 `prefers-reduced-motion: reduce` 下不会播放大段动画。

可选的自动检查（需要 Playwright）：

```bash
python3 -m pip install playwright
python3 -m playwright install chromium
python3 scripts/smoke_test.py
```

## 代码约定

- 保持**单文件、零运行时依赖**；不要引入 CDN、框架或构建工具。
- 颜色、边框、间距优先复用 `:root` 里的 CSS 变量（`--accent`、`--teal`、`--gold`、`--violet` 等）。
- 中文界面用中文注释；数学函数和模式定义用清晰的英文命名。
- 新增交互时同时考虑鼠标、键盘和触摸；不要只做 hover。
- 新增运算时，按 [`docs/DEVELOPMENT.md`](docs/DEVELOPMENT.md) 的清单补齐 `steps`、`draw`、`algebra`、`badge` 和图例。

## 提交 PR

- 一个 PR 只做一件事，说明改了什么、为什么改、怎么验证。
- 涉及视觉的改动请附桌面和手机截图。
- 不要提交 `node_modules/`、浏览器截图缓存或临时日志。

## 报告问题

请带上：浏览器和版本、视口宽度、当前运算模式、复现步骤，以及控制台错误（如果有）。能附分享链接最好。
