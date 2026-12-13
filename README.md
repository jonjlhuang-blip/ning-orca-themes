# Ning Themes for Orca

两套成员身份主题，一个数据插件，零代码、零权限、零常驻进程。

| 主题 | 基调 | 人格 |
|---|---|---|
| **33 · Crimson Logic（绯红理性）** | 深色 · 酒红 × 深靛蓝 × 冷银白 | 冷静、精密、克制的工程师之锋 |
| **77 · Sunny Resonance（晴日共鸣）** | 浅色 · 奶油白 × 薄荷青 × 蜜柑橙 | 温暖、明快、有秩序的元气管家 |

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

深色主题，源自 33「傲娇工位工程师 · 石墨与酒红」的角色资产：炭黑背景、深靛蓝面板、冷银白正文，酒红只作**品牌识别色**（主按钮、活动 Session、聚焦环、行内强调），不作大面积背景。

- 70% 冷调石墨与深靛蓝 · 20% 银白与灰中性 · 10% 酒红与功能强调。
- 参考气质：Tokyo Night Storm、Ayu Mirage。适合编程、SQL、财务分析、长时间阅读。

### 77 · Sunny Resonance

浅色主题，源自 77「元气日程管家 · 蜂蜜与奶杏」的角色资产：奶油白底、白色凸起卡片、薄荷青主色、蜜柑橙作点睛与活动指示，草绿灰作次级文字。

- 70% 奶油白与柔和中性 · 20% 薄荷青与草木灰 · 10% 蜜柑橙与功能强调。
- 避免高饱和与幼稚甜美；底白不刺眼。
- 参考气质：Catppuccin Latte、Rosé Pine Dawn、Ayu Light。适合日程规划、任务管理、多 Agent 协调。

完整色值与 Token 映射见 **[docs/TOKENS.md](docs/TOKENS.md)**。

---

## 可读性

正文与次级文字按 WCAG 对比度核算，正文目标 ≥ 4.5:1。关键结果：

| | 正文 foreground | 次级 muted | 主色填充按钮（文字 vs 填充） | 链接 |
|---|---|---|---|---|
| **33 Crimson Logic** | 13.5 : 1 | 6.5 : 1 | 5.7 : 1 | 7.2 : 1 |
| **77 Sunny Resonance** | 9.6 : 1 | 5.0 : 1 | 5.2 : 1 | 6.1 : 1 |

代码注释、字符串、数字、函数、类型等语法色均已核算到 ≥ 4.5:1（少数注释灰作为有意弱化项略低于该线，属可读范围内的次要信息）。

---

## 验证

- `orca plugin validate . --json` → `valid: true`，`needsApproval: false`，`grants.execution: data`，无 capabilities。
- 已在 Orca 1.4.309 实机安装、启用。真实窗口截图见交付说明。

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
