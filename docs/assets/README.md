# 图片资产

README 和社交预览使用的截图/动图，均由页面本身在本地渲染后截取。

| 文件 | 尺寸 | 用途 |
|---|---|---|
| `hero.png` | 1600×1111 | README 首图；1440×1000 视口、2× DPR 截图后缩放 |
| `mobile.png` | 390×844 | 移动端布局；390×844 视口、2× DPR 截图 |
| `demo.gif` | 800×556 | 8 秒交互演示：特征分解 → SVD → 拖动基向量 → 螺旋预设 |
| `og.png` | 1280×630 | Open Graph / 社交预览图 |
| `badges/*.png` | 高 40（显示 24） | README 徽章：demo、release、license、dependencies、single file |

`release.png` 里写死了 `v1.0.0`；发布新版本时需要同步更新这张徽章。

截图使用默认状态：

```text
A = [1.2 0.7; 0.2 0.9]
B = [0.82 -0.57; 0.57 0.82]
v = (1.35, 0.62)
```

重新截取时，先启动 `python3 -m http.server 8899`，打开
`http://127.0.0.1:8899/`，再使用浏览器或 Playwright 按上表尺寸截图。
`og.png` 的版式以仓库根目录的 README 首图为素材单独排版。
