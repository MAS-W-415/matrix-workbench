<p align="center">
  <a href="./README.md">简体中文</a> · <a href="./README.en.md">English</a>
</p>

<p align="center">
  <a href="https://mas-w-415.github.io/matrix-workbench/">
    <img src="docs/assets/hero.png" alt="矩阵操作台：左侧运算轨道，中间实时几何画布，右侧矩阵编辑与读数" width="100%">
  </a>
</p>

<h1 align="center">矩阵操作台 · Matrix Workbench</h1>

<p align="center">
  改一个数，整个平面跟着动。<br>
  2×2 矩阵的代数、几何与运算流程，在同一个实时界面里。
</p>

<p align="center">
  <a href="https://mas-w-415.github.io/matrix-workbench/"><img alt="Live demo" src="https://img.shields.io/badge/demo-live-f1765a?style=flat-square&labelColor=0a0e0c"></a>
  <a href="https://github.com/MAS-W-415/matrix-workbench/releases"><img alt="Release" src="https://img.shields.io/github/v/release/MAS-W-415/matrix-workbench?style=flat-square&labelColor=0a0e0c"></a>
  <img alt="MIT License" src="https://img.shields.io/badge/license-MIT-67e0bd?style=flat-square&labelColor=0a0e0c">
  <img alt="Zero dependencies" src="https://img.shields.io/badge/dependencies-0-e8c26b?style=flat-square&labelColor=0a0e0c">
  <img alt="Single HTML file" src="https://img.shields.io/badge/single%20file-HTML-b9a4e8?style=flat-square&labelColor=0a0e0c">
</p>

<p align="center">
  <a href="https://mas-w-415.github.io/matrix-workbench/"><b>在线使用 →</b></a>
  &nbsp;·&nbsp;
  <a href="#30-秒演示">演示</a>
  &nbsp;·&nbsp;
  <a href="#功能">功能</a>
  &nbsp;·&nbsp;
  <a href="#快速开始">本地运行</a>
  &nbsp;·&nbsp;
  <a href="#数学速查">数学速查</a>
  &nbsp;·&nbsp;
  <a href="#键盘快捷键">快捷键</a>
</p>

## 这是什么？

一个**单文件、零依赖**的 2×2 矩阵交互操作台。左边选运算，中间看几何，右边改矩阵；下方同步给出表达式、结果和逐项计算步骤。

2×2 刚好小到能一眼看完四个数字，又大到足以展示行列式、特征值、SVD 这些真正有用的结构。它适合：

- 线性代数课上的实时演示；
- 建立「矩阵乘法 / 逆 / 特征方向 / 奇异值」的几何直觉；
- 快速检查一个 2×2 矩阵的 det、trace、rank、特征值和奇异值；
- 导出干净画布，放进笔记、讲义或幻灯片。

## 30 秒演示

<p align="center">
  <img src="docs/assets/demo.gif" alt="演示：切换特征分解和 SVD、拖动基向量、应用矩阵预设" width="800">
</p>

演示里依次切换了**特征分解**和 **SVD**，拖动 `Ae₁` 改写矩阵，再套用一个**螺旋**预设。所有画面都是实时计算，没有预录结果。

## 功能

### 10 个运算模式

| 运算 | 公式 | 画布上能看到什么 |
|---|---|---|
| **变换** | `A` | 单位正方形和单位圆被 A 映射后的形状；在 100% 进度下可直接拖动 `Ae₁` / `Ae₂` |
| **数乘** | `cA` | `c` 从 −2 到 2 连续变化；`det(cA) = c² det A` |
| **幂** | `Aⁿ` | `n = 1…5` 的逐步矩阵，以及 `det(Aⁿ) = det(A)ⁿ` |
| **加法** | `A + B` | `Av`、`Bv`、`(A+B)v` 的平行四边形关系 |
| **复合** | `AB` | `v → Bv → A(Bv)`，把两次变换拆开看 |
| **转置** | `Aᵀ` | A 与 Aᵀ 的列/行互换；det、trace、特征值保持不变 |
| **逆** | `A⁻¹` | `A⁻¹A = I`；奇异矩阵会直接提示不可逆 |
| **行列式** | `det A` | 单位正方形像的**有向面积**；符号表示定向保持或翻转 |
| **特征分解** | `PΛP⁻¹` | 特征方向 → 沿特征方向缩放 → 换回原基；复特征值时给出 `re ± im i` |
| **SVD** | `UΣVᵀ` | 旋转 `Vᵀ` → 拉伸 `Σ` → 旋转 `U` 三步；显示 σ₁、σ₂ 和条件数 κ |

### 实时编辑与读数

- **矩阵 A / B / 向量 v**：直接输入数字，步长 0.1；A 还支持 8 个预设：恒等、旋转、拉伸、剪切、反射、投影、压扁、螺旋。
- **运算流程**：每个运算都有阶段按钮、播放/暂停和进度滑杆；画布、当前矩阵 M、det M 和代数面板同步更新。
- **6 个实时读数**：`det A`、`trace A`、`rank`、定向、特征值、奇异值。
- **5 个图层开关**：网格、单位圆、特征方向、核空间、向量 v；与当前运算无关的开关会自动隐藏。

### 分享、导出与快捷键

- **分享当前状态**：把运算模式、A、B、v、c 和图层开关编码进 URL；点「分享」复制链接，对方打开就是同一个画面。
- **导出 PNG**：把当前画布连同标题、det 和 trace 一起导出，方便贴进笔记或幻灯片。
- **键盘操作**：数字键切换运算，`R` 随机矩阵，`Space` 播放流程，`S` 分享，`E` 导出，`?` 查看帮助。
- **响应式**：桌面三栏、平板两栏、手机单栏；390px 宽度下无横向滚动。

## 快速开始

### 在线使用

打开 <https://mas-w-415.github.io/matrix-workbench/>，不需要安装任何东西。

### 本地打开

```bash
git clone https://github.com/MAS-W-415/matrix-workbench.git
cd matrix-workbench
python3 -m http.server 8899
```

然后访问 <http://127.0.0.1:8899/>。

也可以直接双击 `index.html`。不过「分享」和「导出」在部分浏览器的 `file://` 页面里会受安全策略限制，建议用本地静态服务器。

没有 `npm install`，没有构建步骤，没有 CDN，也没有外部请求。

## 怎么用

1. **选运算**：在左侧「运算」轨道点击一个模式；切换时会自动播放一段 1.5 秒的变换过程。
2. **改矩阵**：在右侧编辑 A（需要时还有 B 和 v），或者点「随机 ↻」，或者套用预设。
3. **看流程**：用 `01 / 02` 阶段按钮、进度滑杆或播放键，观察中间矩阵 M 怎么一步步变成结果。
4. **拖基向量**：在「变换」模式、进度 100% 时，直接拖动画布上的 `Ae₁` / `Ae₂`；它们分别对应 A 的第一列和第二列。
5. **开关图层**：只保留你关心的网格、单位圆、特征方向、核空间或向量。
6. **带走结果**：点「分享」复制当前状态链接，或点「导出」保存 PNG。

> 所有矩阵都是 2×2 实矩阵。数值用双精度计算，界面显示保留 2 位小数；分享链接里的数值保留 3 位小数。

## 键盘快捷键

| 按键 | 作用 |
|:---:|---|
| <kbd>1</kbd> … <kbd>9</kbd> <kbd>0</kbd> | 按顺序切换 10 个运算模式 |
| <kbd>R</kbd> | 随机生成矩阵 A（保证 `\|det A\| ≥ 0.22`） |
| <kbd>Space</kbd> | 播放 / 暂停当前运算流程 |
| <kbd>S</kbd> | 复制当前矩阵状态的分享链接 |
| <kbd>E</kbd> | 导出当前画布为 PNG |
| <kbd>?</kbd> | 打开快捷键帮助 |
| <kbd>Esc</kbd> | 关闭帮助 / 停止播放 |

在输入框里输入数字不会触发运算切换。

## 数学速查

| 量 | 公式 / 含义 | 在操作台里怎么看 |
|---|---|---|
| 行列式 | `det A = ad − bc` | 单位正方形的**有向面积**倍数；负号表示定向翻转 |
| 迹 | `trace A = a + d = λ₁ + λ₂` | 两个特征值之和 |
| 秩 | `rank A ∈ {0, 1, 2}` | `rank < 2` 时画布会被压成一条线或一个点 |
| 定向 | `sign(det A)` | `det > 0` 保持，`det < 0` 翻转，`rank < 2` 压扁 |
| 特征值 | `det(A − λI) = 0` | 实特征值显示两个数；复特征值显示 `re ± im i` |
| 特征向量 | `A v = λ v` | 特征方向在变换后仍留在同一条直线上 |
| 奇异值 | `σᵢ = √λᵢ(AᵀA)`，`σ₁ ≥ σ₂ ≥ 0` | 单位圆像的两条半轴长度 |
| 条件数 | `κ = σ₁ / σ₂` | 接近 1 表示各方向缩放均匀；越大越接近奇异 |
| 逆 | `A⁻¹ = 1/det A · [d −b; −c a]` | 只有 `det A ≠ 0` 时存在；满足 `A⁻¹A = I` |
| 转置 | `(Aᵀ)ᵢⱼ = Aⱼᵢ` | 行列互换；det、trace、特征值不变 |
| SVD | `A = UΣVᵀ` | 先旋转，再沿坐标轴拉伸，最后再旋转 |

更完整的逐运算说明、边界情况和默认矩阵算例见 [`docs/OPERATIONS.md`](docs/OPERATIONS.md)。

## 响应式

<p align="center">
  <img src="docs/assets/mobile.png" alt="矩阵操作台在 390px 宽度下的移动端布局" width="320">
</p>

桌面端是「运算轨道 + 画布 + 矩阵编辑」三栏；窄屏自动变为单栏，运算轨道横向换行，画布和代数面板按顺序堆叠。

## 项目结构

```text
matrix-workbench/
├── index.html              # 整个应用：结构 + 样式 + 数学 + Canvas 渲染
├── README.md               # 简体中文
├── README.en.md            # English
├── LICENSE                 # MIT
├── CONTRIBUTING.md
├── docs/
│   ├── OPERATIONS.md       # 10 个运算的公式、几何与算例
│   ├── DEVELOPMENT.md      # 单文件架构、状态模型、如何新增运算
│   └── assets/
│       ├── hero.png        # README 首图
│       ├── mobile.png      # 移动端截图
│       ├── demo.gif        # 交互演示
│       ├── og.png          # 社交预览图（1280×630）
│       └── README.md       # 资产尺寸与截图状态
└── scripts/
    └── smoke_test.py       # 可选的 Playwright 浏览器冒烟测试
```

## 技术

- **纯 HTML + CSS + JavaScript**，Canvas 2D 实时绘制；没有框架、包管理器或构建产物。
- **单文件应用**：`index.html` 内含全部结构、样式和逻辑；CSS 变量统一管理深色配色。
- **状态可分享**：`mode`、`A`、`B`、`v`、`c`、`show` 写入 URL hash，刷新或转发后能还原。
- **可访问性**：键盘操作、焦点样式、`aria-live` 读数、`prefers-reduced-motion` 适配，以及 Canvas 的文本回退。
- **零外部请求**：字体使用系统字体栈，图标是内联 SVG，图片只用于 README。

开发说明见 [`docs/DEVELOPMENT.md`](docs/DEVELOPMENT.md)。修改 `index.html` 后刷新浏览器即可，不需要重新构建。

## 浏览器支持

面向现代浏览器：Chrome / Edge、Firefox、Safari（均需支持 Canvas 2D、CSS Grid、`<dialog>` 和 `URLSearchParams`）。不支持 Internet Explorer。

## 限制

- 只处理 **2×2 实矩阵**；不是高阶矩阵计算器，也不替代 NumPy。
- 特征分解只在特征值实数且特征向量矩阵可逆时给出 `PΛP⁻¹`；否则会提示复特征值或退化情况。
- 逆模式在 `det A ≈ 0` 时禁用动画并给出奇异提示。
- 分享链接只保存矩阵状态和图层开关，不保存当前进度百分比。

## 贡献

欢迎提 Issue 或 PR。保持单文件、零运行时依赖和现有配色；提交前请按 [`CONTRIBUTING.md`](CONTRIBUTING.md) 的检查清单在桌面和手机宽度各测一遍。

## License

[MIT](LICENSE) © 2026 MAS-W-415
