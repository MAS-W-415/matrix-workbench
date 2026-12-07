# 矩阵操作台 · 开发指南

运行时只有一个文件：仓库根目录的 `index.html`，CSS 与 JavaScript 全部内联。`README.md` 面向使用者，本文件面向修改代码的开发者。项目没有构建步骤，保存文件后刷新浏览器即可。

## 1. 单文件结构

`index.html` 从上到下分为四块：

| 区块 | 内容 |
| --- | --- |
| `<head>` | charset、viewport、`color-scheme: dark`、标题与描述、canonical、Open Graph / Twitter 元数据、JSON-LD、内联 SVG favicon（data URI） |
| `<style>` | 设计令牌、基础样式、导航与分享/导出/帮助按钮、控制台三栏、运算栏、工作台/画布/图例、流程条、代数面板、右侧控件、帮助对话框、toast、响应式、减少动画 |
| `<body>` | noscript 提示、固定导航（品牌 + 分享/导出/帮助 + 状态）、三栏主界面、帮助 `<dialog>`、toast |
| `<script>` | 一个 IIFE，按注释分区：Math → Palette & canvas helpers → Scene drawing → Console state → Share / export / help → Algebra formatting → Operation modes → State & UI → Bind UI → share/export/help 绑定 → keyboard → drag → init |

页面骨架：

```html
<header class="nav">品牌 / #shareBtn / #exportBtn / #helpBtn / 状态</header>
<main class="console">
  <aside class="rail">#opList</aside>
  <section class="workbench">
    .stage         #modeTitle / #mainCanvas / #canvasBadge / #legend
    .flow          #playFlow / #flowSteps / #flowRange / #flowOut
    .stage-readout #stageMatrix / #stageDet
    .algebra       #algExpr / #algResult / #algSteps / #algOp
  </section>
  <aside class="side">A/B/v 输入、#params、读数、显示开关</aside>
</main>
<dialog id="helpDialog">…</dialog>
<div id="toast" role="status" aria-live="polite"></div>
```

左侧模式列表、图例、流程步骤、阶段矩阵、代数和读数都由 JS 写入，HTML 只提供容器。`#bPanel`、`#vPanel`、`#paramPanel` 的显隐由 `updatePanels()` 控制。页面还包含 `noscript` 提示、`focus-visible` 样式、`role="img"` 的 canvas、带 `aria-live` 的读数和 toast；修改交互时不要移除这些可访问性兜底。

常用搜索锚点：

| 要改什么 | 搜索 |
| --- | --- |
| 颜色、字体、间距 | `:root {` |
| 全局状态 | `const S = {` |
| 运算定义 | `const modes = [` |
| 阶段矩阵 | `function stageMatrix` |
| 渲染入口 | `function draw()` |
| 流程/动画 | `function buildFlow`、`function setProgress`、`function animateFlow` |
| 分享 / 导出 | `function stateHash`、`function copyShareLink`、`function exportPng` |
| 键盘快捷键 | `document.addEventListener('keydown'`、`#helpDialog` |
| 事件绑定 | `/* ---------- Bind UI ---------- */` |
| 画布拖拽 | `function hitBasis` |

响应式断点为 1240 / 1080 / 860 / 760 / 620 px：1080 px 以下左侧运算栏变成顶部横向条；860 px 以下工作台与右栏改为单列重排；760 px 以下导航按钮只保留图标；620 px 以下进一步压缩字号和画布比例。另有 `prefers-reduced-motion` 样式。

## 2. 设计令牌

`:root` 中集中定义：

- 颜色：`--bg`、`--bg-2`、`--panel`、`--panel-2`、`--ink`、`--ink-2`、`--muted`、`--faint`、`--line`、`--line-2`。
- 强调色：`--accent`（珊瑚红）、`--teal`、`--gold`、`--violet`，以及对应的 `*-dim` 半透明背景。
- 字体：`--serif`、`--sans`、`--mono`，全部使用本机字体栈，不加载 Web Font。
- 布局：`--max`、`--pad`、`--nav-h`；动画：`--ease`。

Canvas 不读取 CSS 变量。绘制颜色在脚本的 `C` 对象中另有一份（`C.bg`、`C.coral`、`C.teal` 等），字体也在 `text()` / `tag()` 中使用字面量。改品牌色时需同时改 `:root` 和 `C`；图例色点还需要 `.dot.coral`、`.dot.teal`、`.dot.gold`、`.dot.violet`、`.dot.ink` 这类 class。界面目前只有深色主题。

## 3. 状态对象 S

```js
const S = {
  mode: 'transform',
  A: [1.2, 0.7, 0.2, 0.9],
  B: [0.82, -0.57, 0.57, 0.82],
  v: [1.35, 0.62],
  c: 1.4,
  progress: 1,
  show: { grid: true, circle: true, eigen: true, kernel: false, vector: true },
  drag: null,
  playing: false
};
```

约定：

- 矩阵是长度为 4 的扁平数组，行优先：`[a11, a12, a21, a22]`。`apply(A, x, y)` 返回 `[a11x + a12y, a21x + a22y]`。
- `A`、`B` 是 2×2 实矩阵，`v` 是二维实向量；`c` 是数乘模式专用的标量参数。
- `progress ∈ [0, 1]` 是全局流程进度，画布、阶段矩阵、代数都从它派生。
- `show` 的键与 `tGrid` / `tCircle` / `tEigen` / `tKernel` / `tVector` 开关一一对应。
- `drag` 记录正在拖拽的基向量（`'e1'` / `'e2'`），`playing` 记录播放状态。
- 没有 localStorage 或后端；状态可序列化到 URL hash（见第 7 节），刷新或粘贴分享链接时会从 hash 恢复。`progress`、`drag`、`playing` 不写入 hash，所以分享链接打开的是最终状态，不包含播放进度。

输入读取集中在 `readMatrix()`：`parseFloat` 失败时按 0 处理。`syncInputs()` 把状态写回输入框，保留 3 位小数，并跳过当前正在编辑的输入框，避免光标跳动。

常用数学工具：`mul`、`add`、`sub`、`sc`、`det`、`tr`、`inv`、`transpose`、`apply`、`mix`、`rank`、`eigen`、`svd`，以及 `rotation` / `scaling` / `shear` / `reflection` / `projection` 等构造器。

## 4. 运算模式 modes

`modes` 数组是唯一的模式注册表，当前 10 项：

| id | group | name | sym | 关键字段 |
| --- | --- | --- | --- | --- |
| `transform` | 基础 | 变换 | `A` | `usesV`、`stageMode: 'round'` |
| `scalar` | 基础 | 数乘 | `cA` | `param: 'c'`、`stageMode: 'round'` |
| `power` | 基础 | 幂 | `Aⁿ` | 5 个步骤 |
| `add` | 组合 | 加法 | `A+B` | `usesB`、`usesV` |
| `compose` | 组合 | 复合 | `AB` | `usesB`、`usesV` |
| `transpose` | 结构 | 转置 | `Aᵀ` | `stageMode: 'round'` |
| `inverse` | 结构 | 逆 | `A⁻¹` | `stageMode: 'round'`、动态步骤 |
| `det` | 度量 | 行列式 | `det A` | `stageMode: 'round'` |
| `eigen` | 谱 | 特征分解 | `PΛP⁻¹` | `segmentSteps`、动态步骤 |
| `svd` | 谱 | SVD | `UΣVᵀ` | `segmentSteps` |

模式对象字段：

| 字段 | 必需 | 作用 |
| --- | --- | --- |
| `id` | 是 | 唯一标识。`stageMatrix()`、`legendFor()`、`flowAnimated()` 和开关相关性表都按 id 匹配 |
| `group` | 是 | 左侧运算栏的分组；`buildRail()` 按首次出现顺序生成分组 |
| `name` | 是 | 模式标题和按钮文字 |
| `sym` | 是 | 标题旁符号，同时显示在代数面板头部 |
| `span` | 否 | 世界坐标半宽；`draw()` 和 `baseView()` 使用 `m.span || 2.6` |
| `usesB` | 否 | 显示右侧 MATRIX B 面板；缺省为 false |
| `usesV` | 否 | 显示 VECTOR v 面板；缺省为 false |
| `param` | 否 | 目前只识别 `'c'`：显示参数面板并调用 `ensureCParam()` |
| `stageMode` | 否 | 无 `segmentSteps` 时，值为 `'round'` 则 `stageNow()` 用四舍五入确定阶段；否则用 floor |
| `segmentSteps` | 否 | 阶段按 `floor(p * n)` 划分，每步占 1/n 区间；用于 `eigen` / `svd` |
| `steps` | 是 | `(s) => string[]`，返回步骤标签；可依赖当前状态，如逆矩阵的奇异性、特征分解是否存在 |
| `draw` | 是 | `(ctx, view, s, p)`，在 Canvas 上绘制当前进度；自行处理插值 |
| `algebra` | 是 | `(s, p) => { expr, result, calc }`，三段 HTML 字符串 |
| `badge` | 是 | `(s, p) => string`，画布右上角 `#canvasBadge` 的文字 |

注意：**模式定义里没有 `stage` 字段，也没有模式级 `legend`**。当前阶段矩阵统一由 `stageMatrix()` 的 if 链计算；图例由 `legendFor()` 根据 id 决定。`draw()` 与 `stageMatrix()` 往往各自实现同一套进度插值（例如 `transform` 都是 `mix(I, A, smooth(p))`），但并非共用代码，修改时要同步语义。`transpose` 的 `stageMatrix()` 在中点直接切换矩阵，而 `draw()` 用左右分屏和透明度交叉淡化，这是有意为之。

动态步骤的两个例子：`inverse` 在 `|det A| < 1e-7` 时返回 `['A', '不可逆']`；`eigen` 根据 `eigenDecomp()` 的结果返回 2 或 3 个标签，无法对角化时返回 `['A', '不可对角化']` 或复特征值提示。

## 5. 渲染管线

```
编辑 A/B/v、随机、预设
  └─ stopFlow → 更新 S → progress = 1 → refreshAll()

点击模式
  └─ selectMode(id, true)
       ├─ stopFlow
       ├─ S.mode = id；可动画时 progress = 0，否则 = 1
       ├─ syncInputs
       ├─ updatePanels → updateReadouts → buildFlow → updateAlgebra
       ├─ setProgress → updateStage + draw
       ├─ syncHash
       └─ 可动画时 animateFlow(1, 1500)
```

各函数职责：

- `updateReadouts()`：只读取 `S.A`，填充 det、trace、rank、定向、特征值、奇异值。它不反映当前阶段矩阵 M；M 的读数在 `#stageMatrix` / `#stageDet`。
- `updatePanels()`：写入模式标题和符号；按 `usesB` / `usesV` / `param` 显隐面板；写图例；按硬编码的相关性表显隐开关；更新左侧按钮的 active / `aria-pressed`。
- `buildFlow()`：调用 `currentMode().steps(S)` 生成步骤按钮；根据 `flowAnimated()` 禁用播放、滑杆和步骤按钮；最后调用 `updateStage()`。
- `stageMatrix(m, s, p)`：按模式 id 计算当前阶段矩阵 M，供 `#stageMatrix` 和 `#stageDet` 使用。未匹配任何分支时回退为 `A`。
- `updateAlgebra()`：调用 `m.algebra(S, S.progress)`，把 `expr` / `result` / `calc` 写入三列，并更新 `#algOp`。
- `updateStage()`：计算 M，写矩阵 HTML 和 det；用 `stageNow()` 得到当前步骤索引，更新 `01 / 03 · 标签`、步骤按钮高亮、进度百分比和滑杆值。
- `draw()`：`fit()` 处理 DPR → `bgFill()` → 按 `m.span || 2.6` 创建 view → 调用 `m.draw(ctx, view, S, S.progress)` → 更新 `m.badge()`。
- `setProgress(p)`：夹取到 `[0, 1]`，更新阶段和画布；只有阶段索引变化时才调用 `updateAlgebra()`。这是一个性能取舍：如果新模式的代数内容在单个阶段内连续变化，需要在 `draw`/动画路径中额外刷新代数，或像 `power` 一样把变化量化到步骤上。
- `refreshAll()`：`updatePanels` → `updateReadouts` → `buildFlow` → `updateAlgebra` → `setProgress(S.progress)` → `syncHash()`。
- `selectMode(id, auto)`：停止当前动画、切换模式、同步输入，然后按上面的顺序刷新并 `syncHash()`；`auto` 为 true 且允许动画时，从 0 自动播放到 1。

## 6. Canvas 坐标系与绘制辅助

- `fit(canvas)`：把 `devicePixelRatio` 限制在 2，调整画布后备尺寸，`setTransform(dpr, 0, 0, dpr, 0, 0)`，返回逻辑像素下的 `{ ctx, w, h }`。之后所有绘制都使用 CSS 像素坐标。
- `makeView(x0, y0, w, h, span = 3.25)`：创建世界坐标到屏幕坐标的映射。有效缩放为 `s = min(w, h) / (span * 2)`，世界原点在视图中心，y 轴向上：

```js
X: x => x0 + w / 2 + x * s,
Y: y => y0 + h / 2 - y * s
```

  同时提供 `clip(ctx)` 做矩形裁剪。`draw()` 实际传入的 span 是 `m.span || 2.6`。
- `baseView()`：用 canvas 的 `getBoundingClientRect()` 为当前模式创建 view，供拖拽命中测试使用。
- `pointerWorld(ev)`：把 pointer 的 client 坐标反解为世界坐标：

```js
[(ev.clientX - rect.left - view.cx) / view.s,
 -(ev.clientY - rect.top - view.cy) / view.s]
```

- 低层绘制：`line`、`poly`、`dot`、`arrow`、`text`、`tag`。
- 场景绘制：`drawStaticGrid`、`drawMorphGrid`、`drawSquare`、`drawCircleImage`、`drawOriginalSquare`、`drawBasis`、`drawEigenLines`、`drawSampleVector`、`drawKernel`。
- `drawAll(ctx, view, M, opts)` 是常用组合：静态网格、变换后网格、单位圆像、单位正方形像、特征方向、核空间、基向量。`opts` 常用键为 `staticGrid`、`grid`、`circle`、`square`、`eigen`、`kernel`、`basis`，模式通常把 `S.show` 对应项传进去。
- `#canvasBadge` 是 HTML 覆盖层，不是 Canvas 内容；`tag()` 则是画在 Canvas 左上角的文字框。两者不要混淆。

Canvas 字体必须写具体字体名或字体栈；不要在 `ctx.font` 里使用 CSS 变量。新增绘制颜色时优先复用 `C`。

## 7. 分享、导出与帮助

### URL hash 状态

- `stateHash()` 把当前状态写成 `mode`、`A`、`B`、`v`、`c`、`show` 六个查询参数；数字保留 3 位小数，`show` 只列出为 true 的键。
- `syncHash()` 用 `history.replaceState` 把 hash 写回地址栏，不新增历史记录；`file://` 或沙箱环境抛错时静默忽略。它由 `refreshAll()`、`selectMode()`、c 滑杆、显示开关和拖拽结束调用；播放进度和帮助面板状态不写入 hash。
- `restoreFromHash()` 在初始化时读取一次，并监听 `hashchange`：把分享链接粘到当前页面的地址栏也会立即恢复。`mode` 必须能通过 `modeById` 找到；`A` / `B` 必须是 4 个数、`v` 是 2 个数，且范围在 `[-100, 100]`；`c` 会夹取到 `[-2, 2]`；`show` 用逗号列表重建。非法字段会被忽略。`syncHash()` 使用 `replaceState`，不会触发 `hashchange`，因此不会形成循环。
- 分享按钮和 `S` 快捷键调用 `copyShareLink()`：先 `syncHash()`，再复制“去掉旧 hash 的 `location.href` + 当前 `stateHash()`”拼出的链接，这样即使 `replaceState` 被浏览器限制也能得到完整状态。优先使用 `navigator.clipboard`（需要安全上下文），失败时退回临时的 textarea + `document.execCommand('copy')`，结果通过 toast 提示。
- 页面初次打开且没有 hash 时使用 `S` 的默认值；初始化最后会 `selectMode(S.mode, false)`，因此分享链接打开后显示最终状态而不是自动播放。

### PNG 导出

`exportPng()` 由导出按钮或 `E` 键触发：

- 新建一个离屏 canvas，宽度等于当前画布后备宽度，高度为画布高度加页脚（约 62 CSS px × DPR 比例）。
- 先画深色背景，再把 `#mainCanvas` 的当前帧贴上去，最后在页脚写模式名、`m.sym`、`det A`、`trace A` 和固定站点地址。
- 通过 `toBlob(..., 'image/png')` 生成下载文件 `matrix-workbench-<mode-id>.png`，随后释放 object URL 并 toast 提示。
- 导出只包含 Canvas 内容，不包含 HTML 覆盖层（badge、图例、面板）；当前 `S.progress` 对应的画面会被导出。

### 帮助对话框

- `#helpDialog` 是原生 `<dialog>`；帮助按钮、`?`（或 Shift + `/`）打开，关闭按钮、`Esc` 或点击 backdrop 关闭。
- `showModal()` 不可用时退化为设置 `open` 属性；帮助内容里的快捷键列表是手写 HTML，新增快捷键时要同步更新。
- toast 由 `toast(message)` 控制，显示约 2.8 秒，使用 `role="status"` 和 `aria-live="polite"`。

## 8. 事件与交互

事件绑定集中在 `/* ---------- Bind UI ---------- */` 之后：

| 事件 | 行为 |
| --- | --- |
| 左侧 `.op-btn` 点击 | `selectMode(id, true)`，可能自动播放一遍流程，并同步 URL hash |
| A 输入框 `input` | `stopFlow`、清除预设高亮、读取 `S.A`、`progress = 1`、`refreshAll()` |
| B / v 输入框 `input` | `stopFlow`、读取 `S.B` / `S.v`、`progress = 1`、`refreshAll()` |
| `#randomA` | `randomizeA()`：在约 `[-1.5, 1.5]` 内生成随机矩阵，循环直到 `|det A| ≥ 0.22`；同步输入并刷新 |
| `#randomB`、`#randomV` | 在约 `[-1.2, 1.2]` 内随机，刷新 |
| 预设按钮 | 从 `presets` 表取矩阵写入 `S.A`，高亮当前预设，刷新 |
| `#cRange` | 更新 `S.c`，停止播放，保留当前 `progress`，更新阶段、代数和画布，然后 `syncHash()` |
| `#playFlow` | `playFlow()`：播放/暂停；已到末尾时从头播放 |
| 步骤按钮 | `stopFlow`，把进度设为 `i / (n - 1)` |
| `#flowRange` | `stopFlow`，按滑杆值 `setProgress` |
| 显示开关 | 更新 `S.show` 后调用 `draw()` 和 `syncHash()`（不停止播放、不重建流程） |
| `window resize` | 只调用 `draw()`；`fit()` 每帧都会重新读取尺寸 |
| Canvas pointer 事件 | 仅 `transform` 模式、`progress ≥ 0.999`、非 coarse pointer 时可拖基向量 |
| `#shareBtn` | `copyShareLink()`，复制包含当前状态的 URL |
| `#exportBtn` | `exportPng()`，把当前 Canvas 导出为 PNG |
| `#helpBtn` / `#helpClose` / backdrop | 打开或关闭帮助对话框 |

拖拽细节：

- 命中半径为 18 CSS px，目标是 `Ae₁` / `Ae₂` 的箭头端点。
- 拖动 `e1` 修改第一列 `[a11, a21]`，拖动 `e2` 修改第二列 `[a12, a22]`，每个分量夹取到 `[-2.8, 2.8]`。
- 使用 `setPointerCapture` 保持拖拽；`touch-action: pan-y` 允许纵向滚动，触屏/粗指针设备直接禁用该交互。
- 拖拽过程中调用 `syncInputs`、`updateReadouts`、`updateStage`、`updateAlgebra`、`draw`，不重建流程，也不在每次移动时写 hash；`pointerup` / `pointercancel` 结束时若确实拖过，再调用 `syncHash()`。

键盘处理在 `document` 的 `keydown` 监听器中：

- 忽略已 `defaultPrevented`、带 `metaKey` / `ctrlKey` / `altKey` 的按键，以及焦点在 input / textarea / select / `[contenteditable="true"]` 中的按键。
- `1`–`9`、`0` 按 `modes` 数组顺序切换模式（`1` → 第一个，`0` → 第十个）；帮助打开时，除 `?` / `Esc` 外的快捷键都会忽略。
- `R` 随机 A，`Space` 播放/暂停（焦点在 button / a 上时不拦截），`S` 分享，`E` 导出，`?` 或 Shift + `/` 打开帮助，`Esc` 关闭帮助或停止播放。
- 数字键直接索引 `modes`：插入、删除或重排模式会改变快捷键；当前第 11 个模式没有数字键。

初始化顺序：`buildRail()` → 绑定输入/按钮 → `restoreFromHash()` → `syncToggles()` → `syncInputs()` → `selectMode(S.mode, false)` → 若 `document.fonts.ready` 可用则再 `draw()` 一次。`reduced` 在脚本加载时通过 `matchMedia('(prefers-reduced-motion: reduce)')` 读取一次；运行中修改系统设置需要刷新页面。

## 9. 流程与动画

`S.progress` 是唯一进度源。`stageNow()` 把它映射为步骤索引：

```js
if (m.segmentSteps) return Math.floor(p * n) ...;        // 每步 1/n
if (m.stageMode === 'round') return Math.round(p * (n - 1)); // 中点切换
return Math.floor(p * (n - 1));                          // 默认均分
```

`p` 先被夹取到 `[0, 1]`，所以索引落在 `[0, n - 1]`。步骤按钮点击时使用 `i / (n - 1)`，对上述三种映射都能落到对应步骤。

- `animateFlow(to, dur)`：取消旧动画，设置 `S.playing = true`，按钮显示 `❚❚`，用 `requestAnimationFrame` 在 `dur` 毫秒内把进度从当前值按 `smooth(t) = t²(3 − 2t)` 缓动到 `to`；结束恢复 `▶`。模式切换和播放按钮使用 1500 ms。
- `stopFlow()`：取消 rAF，清空 `S.playing`，按钮恢复 `▶`，不改变 `progress`。
- `playFlow()`：若 `flowAnimated()` 为 false 直接返回；减少动画模式下直接跳到 1；正在播放则暂停；已在末尾则先归零；否则播放到 1。
- `flowAnimated()`：当前有两个硬编码例外——`inverse` 在 `|det A| < 1e-7` 时不可动画，`eigen` 在无法分解或矩阵为纯量矩阵时不可动画。返回 false 时，播放、滑杆和步骤按钮都会被禁用，`selectMode` 也不会自动播放。
- 模式内的视觉阶段由各自的 `draw()` 处理，常见写法是把 `p` 乘以阶段数得到 `q`，再用 `mix(..., smooth(q - k))` 串联。`stageMatrix()` 需要维护同样的阶段语义，否则读数会和画面对不上。

## 10. 新增一个运算：检查清单

1. **添加模式对象**到 `const modes = [` 数组中（建议放在同组末尾）。最小结构：

```js
{
  id: 'myop',
  group: '结构',
  name: '我的运算',
  sym: 'f(A)',
  span: 2.6,
  steps: () => ['A', '结果'],
  draw(ctx, view, s, p) { /* ... */ },
  algebra(s) { return { expr: '', result: '', calc: '' }; },
  badge: s => `det A = ${fmt(det(s.A))}`
}
```

   需要 B / v 时加 `usesB: true` / `usesV: true`；阶段需要按中点切换时加 `stageMode: 'round'`；需要每步等宽时加 `segmentSteps: true`。左侧按钮由 `buildRail()` 自动生成，不需要手写 HTML。

2. **在 `stageMatrix()` 增加分支**，否则 `#stageMatrix` 会回退显示 A。分支应放在最后的 `return A;` 之前，例如：

```js
if (m.id === 'myop') return mix(s.A, transpose(s.A), smooth(p));
```

3. **实现 `draw(ctx, view, s, p)`**。优先复用 `drawAll()` 和各场景 helper；需要多视图时参考 `transpose` 的 `makeView` + `clip` 写法。注意把 `S.show` 中相关的开关传进去。

4. **按需扩展 `legendFor(m)`**。默认图例是 `Ae₁ / Ae₂ / 单位正方形像 / 单位圆像 / 网格`；如果新模式的视觉元素不同，必须增加一个 `if (m.id === 'myop')` 分支，否则图例会误导。只使用已有的 `coral` / `teal` / `gold` / `violet` / `ink` 色点；新颜色要同时补 CSS `.dot.*` 和 Canvas `C`。

5. **按需扩展 `updatePanels()` 里的 `relevance` 表**。`tGrid` 恒显示；`tCircle`、`tEigen`、`tKernel`、`tVector` 都是按 id 白名单控制的。新模式下如果这些开关有意义，要把 id 加进对应数组，否则开关会被隐藏。

6. **按需扩展 `flowAnimated()`**。新模式若存在不可动画的退化情况（奇异、无法分解、步骤退化为单步等），在这里返回 false，并让 `steps(S)` 给出对应的占位标签。

7. **检查步骤与阶段语义**。`steps(S)` 的长度就是 `n`；`stageNow()` 会根据 `segmentSteps` / `stageMode` 选择映射。动态步骤（依赖 A）在 A 改动后会由 `refreshAll()` 重建，但拖拽路径只适用于 `transform`，不要假设所有模式都会在拖拽时重建流程。

8. **实现 `algebra(s, p)` 并返回三列 HTML**。可复用 `mHTML`、`vHTML`、`mrow`、`vrow`、`calcList`、`detCalc`；返回对象的键必须正好是 `expr`、`result`、`calc`。如果代数内容随进度连续变化，注意 `setProgress()` 只在阶段变化时刷新它（见第 5 节），需要额外处理。

9. **实现 `badge(s, p)`**。它每帧都会在 `draw()` 中调用，适合放随进度变化的简短读数。

10. **参数扩展要改多处**。当前参数系统只支持 `param: 'c'`：`updatePanels()` 用 `m.param !== 'c'` 判断显隐，`ensureCParam()` 硬编码了滑杆的 DOM、范围和事件。新增其他参数需要扩展 `S`、面板显隐判断、参数控件构建和输入处理，不能只加一个 `param` 字段。

11. **新增共享输入或持久化字段要同步 URL 状态**。当前只有 A、B、v 三组输入；如果要增加新的编辑对象，需要同时改 HTML 容器、`A_IDS` 之类的 id 列表、`readMatrix` / `syncInputs` 的调用方、`updatePanels` 的显隐，以及 `stateHash()` / `restoreFromHash()`（含 `readNumList` 的范围校验）。新增显示开关时还要更新 `toggleMap` 和 `updatePanels()` 的 `relevance` 表。

12. **检查快捷键与模式数量**。数字键 `1`–`0` 直接索引 `modes`，插入/重排模式会改变快捷键；第 11 个模式没有数字键。若模式数量变化，需同步 `#helpDialog` 中的“切换 10 个运算模式”、`<meta name="description">` 里的“10 种运算”、README 的“10 个运算模式”及功能列表，以及 `scripts/smoke_test.py` 的 `MODES` 列表和 `.op-btn === 10` 断言。新增快捷键时同步更新帮助对话框和 `keydown` 处理器，并保持输入框内不触发。

13. **手动回归**。至少检查：新模式出现在正确的分组；自动播放、步骤按钮、滑杆、播放/暂停都正常；切换模式后没有残留 B/v/参数面板；图例、badge、阶段矩阵、代数一致；分享链接能恢复模式、矩阵和显示开关；导出 PNG 含页脚；帮助对话框和快捷键可用；所有 10 个旧模式仍正常。若模式数量变化，README 中的“10 个运算模式”和功能列表也应同步。

## 11. 本地预览与手动测试

在仓库根目录运行：

```bash
python3 -m http.server 8899
```

访问 <http://127.0.0.1:8899/>。项目没有依赖安装步骤；由于脚本是普通内联脚本、没有 `fetch` 或模块加载，直接双击 `index.html` 也能运行，但用 HTTP 服务更接近 GitHub Pages 环境。

### 桌面端

- 打开页面和刷新后控制台无报错；Network 面板没有运行时外部请求或 404（head 中的 canonical/OG 只是元数据，不会被页面加载）。
- 依次点击全部 10 个模式：标题、符号、图例、画布、阶段矩阵、det、代数三列都更新；默认会自动播放一遍。
- 每个模式都试一遍：点击各步骤按钮、拖动进度滑杆、播放/暂停、再播放到末尾。
- 修改 A 的四个输入，确认 det / trace / rank / 定向 / 特征值 / 奇异值实时更新；修改 B 和 v 只在相关模式可见。
- 试一遍随机 A/B/v 和全部预设；在 `transform` 模式且进度为 100% 时拖动 `Ae₁` / `Ae₂`，确认输入框和画布同步。
- 切换显示开关，确认只影响对应绘制；无意义的开关在对应模式下应被隐藏。
- 调整窗口宽度，检查 1240 / 1080 / 860 / 760 / 620 px 附近的布局不溢出、不重叠。
- 在输入框外按 `1`–`0`、`R`、`Space`、`S`、`E`、`?`、`Esc`，确认快捷键行为与帮助说明一致；在输入框内输入同样字符时不应触发。

### 分享、导出与帮助

- 点击“分享”后 toast 出现，地址栏 hash 包含 `mode`、`A`、`B`、`v`、`c`、`show`；在新标签页打开该链接，模式、矩阵、向量和显示开关应恢复。
- 刷新页面后状态应从 hash 恢复；播放进度不会恢复，默认显示最终状态。
- 手动构造非法 hash（例如 `mode=nope`、`A=1,2`、范围外的数字），页面应回退到默认值或忽略非法字段，不报错。
- 点击“导出”或按 `E`，确认下载 `matrix-workbench-<mode-id>.png`，图片包含当前画布和页脚（模式名、det/trace、站点地址），不包含 HTML 面板。
- 点击帮助按钮或按 `?`，确认 `<dialog>` 打开；`Esc`、关闭按钮、点击遮罩都能关闭；帮助打开时数字键不应切换模式。
- 分享/导出后再操作，toast 不应遮挡关键按钮；多次点击时计时器应重置而不是叠加。

### 移动端

- 用 DevTools 的 375×667 左右视口，或真实触屏设备检查。
- 左侧运算栏换行后仍可点击；画布、流程条、代数、输入面板按单列顺序排列，没有横向滚动。
- 触屏下基向量拖拽被禁用是预期行为（`pointer: coarse`）；流程滑杆、步骤按钮、数字输入仍可用。
- 矩阵输入框在小屏下字号为 16px，避免 iOS 聚焦缩放（向量输入框仍为 14px）；画布提示文字在 620 px 以下隐藏。
- 760 px 以下导航按钮只显示图标；帮助对话框宽度不超过视口，toast 不被裁切。

### 全部模式的检查点

| 模式 | 检查点 |
| --- | --- |
| `transform` | 自动插值 I → A；拖动基向量；badge 显示 det A |
| `scalar` | 参数面板出现；c 滑杆改变 cA；det 按 c² 缩放 |
| `power` | A¹…A⁵ 五步；金色迭代路径和阶段矩阵一致 |
| `add` | B、v 面板出现；Av → Bv → (A+B)v 三步 |
| `compose` | B、v 面板出现；原始 → Bv → A(Bv)；结果矩阵为 AB |
| `transpose` | 左右分屏 A / Aᵀ；中点切换；标签和透明度正确 |
| `inverse` | 非奇异时从 A 插值到 I（步骤标签为 A / A⁻¹A = I）；试试 A = `[1, 2, 2, 4]`，应显示“不可逆”且流程禁用 |
| `det` | 单位正方形 → A·□；负行列式（如反射预设）显示“定向翻转” |
| `eigen` | 可对角化矩阵显示 P / Λ / P⁻¹ 三步；旋转预设显示复特征值；纯量矩阵走 λI 分支，不可对角化的重根走退化分支 |
| `svd` | Vᵀ → Σ → U 三步；σ₁、σ₂ 与 `#roSigma` 一致；badge 中的 κ 正确 |

### 控制台与边界

- 控制台无 error / warning、无未捕获异常；除 `fmt` 有意显示的 `∞` 外，不应出现 NaN 或 Infinity。
- 奇异矩阵、复特征值、零矩阵、极大/极小输入各试一次。
- 在系统开启“减少动态效果”后重新加载：模式切换不再自动播放，播放按钮直接跳到最终状态。
- 检查 `#canvasBadge` 与 `#stageMatrix` 的 det 是否一致；`stageMatrix` 与 `draw` 的阶段语义不同步是常见回归来源。

以上是主要验证方式。仓库还提供一个可选的浏览器冒烟脚本 `scripts/smoke_test.py`，需要单独安装 Playwright + Chromium（仅开发用，不是运行时依赖）：

```bash
python3 -m pip install playwright
python3 -m playwright install chromium
python3 scripts/smoke_test.py
```

脚本会启动临时 HTTP 服务，检查 10 个模式、键盘切换、帮助对话框、URL hash、分享 toast、PNG 下载、390px 无横向滚动和控制台错误。它不是完整的测试套件；仓库没有 `package.json`、统一的测试运行器配置或 CI。若要扩展自动化，建议（尚未实现）优先覆盖纯函数（`mul`、`eigen`、`svd`、`stageNow`）和更多边界矩阵。提交前检查清单另见 `CONTRIBUTING.md`。

## 12. 当前约束

- **只有 2×2 实矩阵**：`A`、`B` 是 4 元扁平数组；`eigen()` 对复特征值只返回实部/虚部用于展示，没有复数矩阵运算。SVD 也是 2×2 的解析实现。
- **无构建步骤**：没有打包器、转译器或依赖清单；直接编辑 `index.html`。
- **运行时不请求外部资源**：没有 CDN、Web Font 或分析脚本；favicon 和噪点纹理都是内联 data URI。`<head>` 中的 canonical、OG/Twitter URL 和 JSON-LD 指向 GitHub Pages，OG 图片路径为 `docs/assets/og.png`，供搜索引擎/社交抓取器使用，不是页面运行时资源。
- **Canvas 2D**：绘制全部通过 Canvas 2D API 完成，没有 SVG/WebGL 渲染层；DPR 上限为 2。导出使用 `canvas.toBlob`。
- **GitHub Pages**：从 `main` 分支根目录发布静态页面，不依赖服务端或路由。
- **URL hash 状态**：没有 localStorage 或后端；`stateHash()` / `restoreFromHash()` 保存可分享的模式、矩阵、向量、`c` 和显示开关，不保存 `progress`、拖拽或播放状态。
- **硬编码站点地址**：canonical、OG/Twitter、JSON-LD 和导出 PNG 页脚都使用 `https://mas-w-415.github.io/matrix-workbench/`；部署到其他域名或 fork 时需要同步这些地址及 `docs/assets/og.png` 路径。
- **docs 目录**：`docs/DEVELOPMENT.md` 是开发文档，`docs/OPERATIONS.md` 是逐运算说明，`docs/assets/` 是 README/社交预览图；应用运行时不加载它们。
- **浏览器 API**：使用 Canvas、`requestAnimationFrame`、Pointer Events、`matchMedia`、`document.fonts.ready`、`URLSearchParams`、`history.replaceState`、`<dialog>`、Clipboard API（带 `execCommand` 回退）和 `canvas.toBlob`，面向现代浏览器。
- **可选冒烟测试**：`scripts/smoke_test.py` 使用 Playwright + Chromium，需单独安装；仓库没有 CI、`package.json` 或统一的测试运行器配置，提交前仍以手动检查为主。
- **深色单主题**：界面固定为深色，没有主题切换。
