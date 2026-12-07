<p align="center">
  <a href="./README.md">简体中文</a> · <a href="./README.en.md">English</a>
</p>

<p align="center">
  <a href="https://mas-w-415.github.io/matrix-workbench/">
    <img src="docs/assets/hero.png" alt="Matrix Workbench: operation rail, live geometry canvas, matrix editor and readouts" width="100%">
  </a>
</p>

<h1 align="center">Matrix Workbench</h1>

<p align="center">
  Change one number. Watch the whole plane move.<br>
  Algebra, geometry and the operation flow of a 2×2 matrix — in one live interface.
</p>

<p align="center">
  <a href="https://mas-w-415.github.io/matrix-workbench/"><img alt="Live demo" src="https://img.shields.io/badge/demo-live-f1765a?style=flat-square&labelColor=0a0e0c"></a>
  <a href="https://github.com/MAS-W-415/matrix-workbench/releases"><img alt="Release" src="https://img.shields.io/github/v/release/MAS-W-415/matrix-workbench?style=flat-square&labelColor=0a0e0c"></a>
  <img alt="MIT License" src="https://img.shields.io/badge/license-MIT-67e0bd?style=flat-square&labelColor=0a0e0c">
  <img alt="Zero dependencies" src="https://img.shields.io/badge/dependencies-0-e8c26b?style=flat-square&labelColor=0a0e0c">
  <img alt="Single HTML file" src="https://img.shields.io/badge/single%20file-HTML-b9a4e8?style=flat-square&labelColor=0a0e0c">
</p>

<p align="center">
  <a href="https://mas-w-415.github.io/matrix-workbench/"><b>Open the workbench →</b></a>
  &nbsp;·&nbsp;
  <a href="#demo">Demo</a>
  &nbsp;·&nbsp;
  <a href="#features">Features</a>
  &nbsp;·&nbsp;
  <a href="#quick-start">Quick start</a>
  &nbsp;·&nbsp;
  <a href="#math-cheat-sheet">Math</a>
  &nbsp;·&nbsp;
  <a href="#keyboard-shortcuts">Shortcuts</a>
</p>

## What is it?

A **single HTML file, zero dependencies** interactive 2×2 matrix workbench. Pick an operation on the left, edit A/B/v on the right, and watch the geometry, the matrix factors and the step-by-step algebra update together.

A 2×2 matrix is small enough to read at a glance, yet rich enough to show determinants, eigenvalues, SVD and the difference between composition and addition. It is useful for:

- live linear-algebra demos;
- building intuition for matrix multiplication, inverses, eigenvectors and singular values;
- quickly checking `det`, `trace`, `rank`, eigenvalues and singular values of a 2×2 matrix;
- exporting a clean canvas for notes, handouts or slides.

## Demo

<p align="center">
  <img src="docs/assets/demo.gif" alt="Demo: switching between eigen decomposition and SVD, dragging a basis vector, applying a preset" width="800">
</p>

The demo switches between **eigen decomposition** and **SVD**, drags `Ae₁` to rewrite matrix A, then applies the **spiral** preset. Every frame is computed live — nothing is pre-recorded.

## Features

### 10 operation modes

| Operation | Formula | What the canvas shows |
|---|---|---|
| **Transform** | `A` | The image of the unit square and unit circle; drag `Ae₁` / `Ae₂` to edit A at 100% progress |
| **Scalar** | `cA` | `c` from −2 to 2; `det(cA) = c² det A` |
| **Power** | `Aⁿ` | Steps `n = 1…5`, with `det(Aⁿ) = det(A)ⁿ` |
| **Add** | `A + B` | The parallelogram relation between `Av`, `Bv` and `(A+B)v` |
| **Compose** | `AB` | `v → Bv → A(Bv)`, splitting the two transforms apart |
| **Transpose** | `Aᵀ` | Rows and columns swap; det, trace and eigenvalues stay fixed |
| **Inverse** | `A⁻¹` | `A⁻¹A = I`; singular matrices are reported instead of silently failing |
| **Determinant** | `det A` | The signed area scale of the unit square; the sign reports orientation |
| **Eigen** | `PΛP⁻¹` | Eigen directions → stretch along them → back to the original basis; complex roots shown as `re ± im i` |
| **SVD** | `UΣVᵀ` | Rotate `Vᵀ` → stretch `Σ` → rotate `U`; shows σ₁, σ₂ and condition number κ |

### Live editing and readouts

- Edit **A / B / vector v** directly, or apply one of eight presets to A: identity, rotate, scale, shear, reflect, project, squash, spiral.
- Each mode has **step buttons, play/pause and a scrubber**; the canvas, current matrix M, `det M` and the algebra panel stay in sync.
- Six live readouts: `det A`, `trace A`, `rank`, orientation, eigenvalues and singular values.
- Five layer switches: grid, unit circle, eigen directions, kernel and vector v. Switches that do not apply to the current mode are hidden.

### Share, export and keyboard

- **Shareable state**: mode, A, B, v, c and layer switches are encoded in the URL hash. The Share button copies the link; opening it restores the same view.
- **PNG export**: download the current canvas with its title, `det` and `trace` — ready for notes or slides.
- **Keyboard**: digits switch modes, `R` randomizes A, `Space` plays the flow, `S` shares, `E` exports and `?` opens help.
- **Responsive**: three columns on desktop, two on tablet, one on phones. No horizontal scroll at 390 px.

## Quick start

### Online

Open <https://mas-w-415.github.io/matrix-workbench/> — nothing to install.

### Locally

```bash
git clone https://github.com/MAS-W-415/matrix-workbench.git
cd matrix-workbench
python3 -m http.server 8899
```

Then open <http://127.0.0.1:8899/>.

You can also double-click `index.html`, but some browsers restrict Clipboard and download behavior on `file://` pages; a local static server is recommended.

There is no `npm install`, no build step, no CDN and no external request.

## How to use

1. **Pick an operation** from the left rail. Switching modes auto-plays a 1.5 s transition.
2. **Edit the matrices** on the right, hit **Random ↻**, or apply a preset.
3. **Scrub the flow** with the step buttons, the range slider or the play button to see how the current matrix M becomes the result.
4. **Drag basis vectors** in Transform mode at 100% progress. `Ae₁` / `Ae₂` are the first and second columns of A.
5. **Toggle layers** to keep only the grid, unit circle, eigen directions, kernel or vector.
6. **Take it with you**: Share copies a state link, Export saves a PNG.

> All matrices are real 2×2 matrices. Values are computed in double precision and displayed to two decimals; shared links keep three decimals.

## Keyboard shortcuts

| Key | Action |
|:---:|---|
| <kbd>1</kbd> … <kbd>9</kbd> <kbd>0</kbd> | Switch through the 10 operation modes |
| <kbd>R</kbd> | Randomize matrix A (keeps `\|det A\| ≥ 0.22`) |
| <kbd>Space</kbd> | Play / pause the current flow |
| <kbd>S</kbd> | Copy a share link for the current state |
| <kbd>E</kbd> | Export the current canvas as PNG |
| <kbd>?</kbd> | Open keyboard help |
| <kbd>Esc</kbd> | Close help / stop playback |

Digits typed inside an input do not trigger mode switching.

## Math cheat sheet

| Quantity | Formula / meaning | Where to see it |
|---|---|---|
| Determinant | `det A = ad − bc` | Signed area scale of the unit square; negative means orientation flip |
| Trace | `trace A = a + d = λ₁ + λ₂` | Sum of the eigenvalues |
| Rank | `rank A ∈ {0, 1, 2}` | Rank < 2 collapses the plane to a line or a point |
| Orientation | `sign(det A)` | Positive keeps, negative flips, rank < 2 squashes |
| Eigenvalues | `det(A − λI) = 0` | Real roots, or `re ± im i` when complex |
| Eigenvectors | `A v = λ v` | Directions that stay on the same line after the transform |
| Singular values | `σᵢ = √λᵢ(AᵀA)`, `σ₁ ≥ σ₂ ≥ 0` | Semi-axes of the image of the unit circle |
| Condition number | `κ = σ₁ / σ₂` | Near 1 means uniform scaling; large means nearly singular |
| Inverse | `A⁻¹ = 1/det A · [d −b; −c a]` | Exists iff `det A ≠ 0`; `A⁻¹A = I` |
| Transpose | `(Aᵀ)ᵢⱼ = Aⱼᵢ` | Swap rows/columns; det, trace and eigenvalues are unchanged |
| SVD | `A = UΣVᵀ` | Rotate, stretch along the axes, rotate again |

For per-operation formulas, edge cases and worked examples, see [`docs/OPERATIONS.md`](docs/OPERATIONS.md) (Chinese).

## Responsive

<p align="center">
  <img src="docs/assets/mobile.png" alt="Matrix Workbench at 390 px width" width="320">
</p>

The desktop layout is “operation rail + canvas + matrix editor”; narrow screens collapse it into a single column with a wrapping operation rail.

## Project structure

```text
matrix-workbench/
├── index.html              # the whole app: markup + CSS + math + Canvas rendering
├── README.md               # 简体中文
├── README.en.md            # English
├── LICENSE                 # MIT
├── CONTRIBUTING.md
├── docs/
│   ├── OPERATIONS.md       # formulas, geometry and examples for all 10 modes
│   ├── DEVELOPMENT.md      # architecture, state model and how to add an operation
│   └── assets/             # README screenshots and social preview
└── scripts/
    └── smoke_test.py       # optional Playwright browser smoke test
```

## Tech

- **Vanilla HTML + CSS + JavaScript**, rendered with Canvas 2D. No framework, package manager or build output.
- **Single-file app**: `index.html` contains the markup, styles and logic; CSS variables hold the dark palette.
- **Shareable state**: `mode`, `A`, `B`, `v`, `c` and `show` live in the URL hash.
- **Accessible by default**: keyboard operation, focus styles, `aria-live` readouts, reduced-motion support and a text fallback for the canvas.
- **No runtime requests**: system font stack, inline SVG icons, and no CDN or analytics.

See [`docs/DEVELOPMENT.md`](docs/DEVELOPMENT.md) (Chinese) for the architecture and a checklist for adding a new operation.

## Browser support

Modern Chrome / Edge, Firefox and Safari (Canvas 2D, CSS Grid, `<dialog>`, `URLSearchParams`). Internet Explorer is not supported.

## Limits

- Only **real 2×2 matrices**; this is not a general matrix library.
- Eigen decomposition is shown only when the eigenvalues are real and P is invertible; otherwise the UI reports complex or degenerate cases.
- The inverse mode disables its flow when `det A ≈ 0`.
- Share links store the matrix state and layer switches, not the current progress percentage.

## Contributing

Issues and PRs are welcome. Keep the app single-file, zero-dependency and consistent with the existing palette; test at desktop and phone widths before opening a PR. See [`CONTRIBUTING.md`](CONTRIBUTING.md) (Chinese).

## License

[MIT](LICENSE) © 2026 MAS-W-415
