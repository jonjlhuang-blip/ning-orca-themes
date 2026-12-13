# Ning Themes for Orca

两套成员身份主题，一个数据插件，零代码、零权限、零常驻进程。

| 主题 | 基调 | 人格 |
|---|---|---|
| **33 · Crimson Logic（绯红理性）** | 深色 · 酒红 × 深靛蓝 × 冷银白 | 冷静、精密、克制的工程师之锋 |
| **77 · Sunny Resonance（晴日共鸣）** | 浅色 · 奶油白 × 尘玫瑰 × 蜜金 | 温暖、明快、有秩序的元气管家（取样自 77 头像） |

![并排对比](docs/shots/compare.png)

两套主题共享同一套功能语义与信息层级，但配色、表面层级和强调逻辑各自成型——不是「只换一个品牌色」。

---

## 安装

Orca **1.4.246 及以上**。主题属于纯数据贡献（`execution: "data"`），安装与启用**不需要授权审批**。

### 方式一：Git URL（推荐）

在 Orca 的 **设置 → 插件 → 添加插件 → Git URL**，粘贴：

```
https://github.com/jonjlhuang-blip/ning-orca-themes
```

或用 CLI：

```sh
orca plugin install jonjlhuang-blip/ning-orca-themes
orca plugin install https://github.com/jonjlhuang-blip/ning-orca-themes      # 等价，自动取最新 vX.Y.Z 标签
```

### 方式二：本地文件夹

```sh
git clone https://github.com/jonjlhuang-blip/ning-orca-themes
orca plugin install ./ning-orca-themes
```

### 启用主题

设置 → **外观（Appearance）** → 在深色 / 浅色主题列表选择：

- `33 · Crimson Logic`
- `77 · Sunny Resonance`

终端配色在同页的终端主题列表中并列提供（`33 · Crimson Logic Terminal` / `77 · Sunny Resonance Terminal`）。

---

## 覆盖范围

在 Orca 官方公开主题接口（`schemaVersion: 1`，70 个允许的 token）范围内统一覆盖：

- App UI、侧栏（活动 / 非活动 Session 指示条）、Tab 栏
- 命令面板、输入框、边框、Ring / Focus
- Chat / Agent 输出（用户气泡、行内代码、代码块、选区、加粗）
- Markdown（标题、引用、列表、表格、链接、插入 / 删除）
- 代码编辑器语法高亮（SQL、Python、JSON、Markdown 等 TextMate scope）
- 终端 ANSI 16 色 + 光标 + 选区
- Git Diff（新增 / 删除 / 行号槽 / 强调背景）与文件树状态色
- 按钮 / Hover / Selected / Success / Warning / Error

---

## 设计说明

### 33 · Crimson Logic

深色主题，源自 33「傲娇工位工程师 · 石墨与酒红」的角色资产：偏亮的靛蓝石墨背景、冷银白正文，酒红作**品牌识别色**并**贯穿多个交互面**——主按钮、活动 Session 高亮块、命令面板选中、聚焦环、行内代码、用户气泡、加粗强调，让酒红成为可感知的存在而不压过正文。

- 60% 冷调石墨与深靛蓝 · 22% 银白与灰中性 · 18% 酒红与功能强调。
- 背景取 `#1C212C`（靛蓝石墨，比纯黑柔和），白字用 `#D4D8E2` 柔化不刺眼，长时间阅读不累。
- 参考气质：Tokyo Night Storm、Ayu Mirage。适合编程、SQL、财务分析、长时间阅读。

### 77 · Sunny Resonance

浅色主题，取色自 **77 的角色头像**：奶油底、尘玫瑰（粉发 / 爱心）、蜜金（星火 / 腮红）、暖褐（瞳色）、橄榄裙、炭灰格纹衫、淡蓝星点。主色为尘玫瑰，配蜜金作活动指示与点睛、暖褐作次级文字、橄榄与暖蓝作功能语义色。

- 70% 奶油白与柔和暖中性 · 20% 尘玫瑰与暖褐 · 10% 蜜金与功能强调。
- 避免高饱和与幼稚甜美；奶油底不刺眼。
- 参考气质：Catppuccin Latte、Rosé Pine Dawn、Ayu Light。适合日程规划、任务管理、多 Agent 协调。

完整色值与 Token 映射见 **[docs/TOKENS.md](docs/TOKENS.md)**。

---

## 可读性

正文与次级文字按 WCAG 对比度核算，正文目标 ≥ 4.5:1。关键结果：

| | 正文 foreground | 次级 muted | 主色填充按钮（文字 vs 填充） | 链接 |
|---|---|---|---|---|
| **33 Crimson Logic** | 11.3 : 1 | 6.2 : 1 | 5.0 : 1 | 5.4 : 1 |
| **77 Sunny Resonance** | 9.6 : 1 | 5.0 : 1 | 5.2 : 1 | 6.1 : 1 |

代码注释、字符串、数字、函数、类型等语法色均已核算到 ≥ 4.5:1（少数注释灰作为有意弱化项略低于该线，属可读范围内的次要信息）。

---

## 验证

- `orca plugin validate . --json` → `valid: true`，`needsApproval: false`，`grants.execution: data`，无 capabilities。
- 在 Orca 1.4.309 上，经 **Git URL 端到端安装**：`orca plugin install https://github.com/jonjlhuang-blip/ning-orca-themes` → 安装为 `jonjlhuang-blip.ning-orca-themes@1.0.0`（commit `246a246`），`content-only`、`data`、已启用。
- 安装后渲染 id 注册为 `plugin:jonjlhuang-blip.ning-orca-themes/crimson-logic-33` 与 `…/sunny-resonance-77`。
- `docs/shots/preview-33.png`、`preview-77.png` 与 `compare.png` 是**按主题 JSON 真实色值渲染的 Token 精确样张**（含 rail、活动/非活动 Session、Tab、Chat、代码、Diff、命令面板、ANSI 终端），用于整体视觉评审。

### 已知限制

- 插件主题的**实机窗口截图**无法在后台无头捕获：Orca 的 `plugin shot --theme` 只强制内置 light/dark，不会绘制插件主题；要截插件主题必须把插件设为当前活动主题、让 Orca 轮询器可见，这会改变正在使用的窗口配色。为避免打断当次使用中的会话，本次以精确样张交付；实机截图可在窗口空闲时补拍。
- 颜色预览与对比度基于色值静态核算；实际渲染受系统字体平滑与显示器色彩管理影响。

---

## 兼容性

| 项目 | 值 |
|---|---|
| Orca | `>= 1.4.246`（主题公开 token + 派生发布者机制的下限） |
| 已验证版本 | 1.4.309 |
| 执行级别 | `data`（纯数据，无代码、无权限） |
| Manifest | `manifestVersion: 2` |

---

## 实现与来源

- **原创设计**：两套色板、Token 映射、语法配色、ANSI 配色均为原创，依据本机 33 / 77 角色卡与人格设定调校。
- **复用官方实现**：直接沿用 Orca 官方 Tokyo Night / Nord / Catppuccin / Ayu 主题插件的**目录结构、Manifest 形态、主题 / 终端 JSON schema**，未自研主题引擎、未修改 Orca 本体。
- 主题文件结构：`orca-plugin.json`（manifest v2）+ `themes/*.json` + `terminal/*.json`。
- `tools/build_specimen.py` 读取主题 JSON 生成预览页（仅用于文档展示，不进入安装内容）。

## 许可

MIT。见 [LICENSE](LICENSE)。
