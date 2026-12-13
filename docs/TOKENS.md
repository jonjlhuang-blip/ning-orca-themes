# 颜色与 Token 参考

两套主题的完整 Token 与终端 ANSI 色值。所有色值为 6 位十六进制，可直接复用到其它个人工具。整体观感见 `docs/shots/compare.png`。

## 33 · Crimson Logic（深色）

- 文件：`themes/crimson-logic-33.json`, `terminal/crimson-logic-33.json`
- `base`: **dark**
- `--background`: `#181C26`

### Core

| Token | 色值 |
|---|---|
| `--background` | `#181C26` |
| `--editor-surface` | `#181C26` |
| `--foreground` | `#E2E5ED` |
| `--card` | `#1E2330` |
| `--card-foreground` | `#E2E5ED` |
| `--popover` | `#222836` |
| `--popover-foreground` | `#E2E5ED` |
| `--primary` | `#A24A5D` |
| `--primary-foreground` | `#F6ECEE` |
| `--secondary` | `#252B38` |
| `--secondary-foreground` | `#D5DAE4` |
| `--muted` | `#242A36` |
| `--muted-foreground` | `#97A1B3` |
| `--accent` | `#2E3546` |
| `--accent-foreground` | `#E6E9F0` |
| `--border` | `#303746` |
| `--floating-border` | `#3A4354` |
| `--menu-separator` | `#262D3A` |
| `--input` | `#222836` |
| `--ring` | `#B65D72` |
| `--text-link` | `#D19AA8` |
| `--theme-accent-foreground` | `#F6ECEE` |
| `--editor-selection` | `#343B4C` |

### Sidebar

| Token | 色值 |
|---|---|
| `--sidebar` | `#1B2029` |
| `--sidebar-foreground` | `#C3C9D6` |
| `--sidebar-primary` | `#A24A5D` |
| `--sidebar-primary-foreground` | `#F6ECEE` |
| `--sidebar-accent` | `#2A3140` |
| `--sidebar-accent-foreground` | `#E2E5ED` |
| `--sidebar-border` | `#2A3140` |
| `--sidebar-ring` | `#B65D72` |

### Worktree sidebar

| Token | 色值 |
|---|---|
| `--worktree-sidebar` | `#1B2029` |
| `--worktree-sidebar-foreground` | `#C3C9D6` |
| `--worktree-sidebar-accent` | `#2A3140` |
| `--worktree-sidebar-accent-foreground` | `#E2E5ED` |
| `--worktree-sidebar-border` | `#2A3140` |
| `--worktree-sidebar-section-divider` | `#2A3140` |
| `--worktree-sidebar-ring` | `#B65D72` |
| `--worktree-sidebar-active` | `#C58A9A` |
| `--worktree-sidebar-active-border` | `#3A4152` |

### Tab

| Token | 色值 |
|---|---|
| `--tab-bar` | `#161A22` |
| `--tab-active` | `#222836` |
| `--tab-active-foreground` | `#E2E5ED` |

### Chat

| Token | 色值 |
|---|---|
| `--chat-user-message` | `#2A3140` |
| `--chat-bold-foreground` | `#F0F2F7` |
| `--chat-muted-foreground` | `#97A1B3` |
| `--chat-inline-code` | `#20252F` |
| `--chat-inline-code-foreground` | `#D69AA8` |
| `--chat-inline-code-border` | `#303746` |
| `--chat-code-block` | `#1C212B` |
| `--chat-selection` | `#343B4C` |
| `--chat-selection-foreground` | `#F2F4F8` |

### Git / Diff

| Token | 色值 |
|---|---|
| `--diff-added` | `#80A99A` |
| `--diff-added-background` | `#223028` |
| `--diff-added-emphasis` | `#2C3D33` |
| `--diff-added-gutter` | `#80A99A` |
| `--diff-removed` | `#E07880` |
| `--diff-removed-background` | `#2E2530` |
| `--diff-removed-emphasis` | `#3C2F3A` |
| `--diff-removed-gutter` | `#E07880` |
| `--git-decoration-added` | `#80A99A` |
| `--git-decoration-modified` | `#C5A477` |
| `--git-decoration-deleted` | `#E07880` |
| `--git-decoration-renamed` | `#87A5CA` |
| `--git-decoration-untracked` | `#80A99A` |
| `--git-decoration-copied` | `#B98ACB` |
| `--git-decoration-ignored` | `#6A7386` |

### Chart

| Token | 色值 |
|---|---|
| `--chart-1` | `#C58A9A` |
| `--chart-2` | `#87A5CA` |
| `--chart-3` | `#C5A477` |
| `--chart-4` | `#80A99A` |
| `--chart-5` | `#B98ACB` |

### Badge

| Token | 色值 |
|---|---|
| `--host-badge` | `#2A3140` |
| `--host-badge-foreground` | `#C99EA9` |

### Split

| Token | 色值 |
|---|---|
| `--split-divider` | `#262D3A` |
| `--split-divider-hover` | `#3A4354` |

### 对比度（相对 `--background`）

| 用途 | Token | 值 | 对比度 |
|---|---|---|---|
| 正文 | `--foreground` | `#E2E5ED` | 13.52 : 1 |
| 次级文字 | `--muted-foreground` | `#97A1B3` | 6.54 : 1 |
| 链接 | `--text-link` | `#D19AA8` | 7.22 : 1 |
| 主色（作文字） | `--primary` | `#A24A5D` | 2.98 : 1 |
| Chat 次级 | `--chat-muted-foreground` | `#97A1B3` | 6.54 : 1 |
| 侧栏文字 | `--sidebar-foreground` | `#C3C9D6` | 10.26 : 1 |
| 主按钮文字 / 填充 | `--primary-foreground` on `--primary` | `#F6ECEE` | 4.94 : 1 |

### 终端 ANSI

| Key | 色值 |
|---|---|
| `background` | `#181C26` |
| `foreground` | `#C9CEDA` |
| `cursor` | `#C58A9A` |
| `cursorAccent` | `#181C26` |
| `selectionBackground` | `#343B4C` |
| `selectionForeground` | `#F2F4F8` |
| `black` | `#2B3242` |
| `red` | `#E06C75` |
| `green` | `#7FB58A` |
| `yellow` | `#C9A86A` |
| `blue` | `#82A7D6` |
| `magenta` | `#B98ACB` |
| `cyan` | `#6FB0A6` |
| `white` | `#C9CEDA` |
| `brightBlack` | `#6A7386` |
| `brightRed` | `#EC8089` |
| `brightGreen` | `#95C69E` |
| `brightYellow` | `#D9BC82` |
| `brightBlue` | `#97BAE2` |
| `brightMagenta` | `#C99CDA` |
| `brightCyan` | `#84C4B9` |
| `brightWhite` | `#F0F2F7` |
| `bold` | `#F0F2F7` |


---

## 77 · Sunny Resonance（浅色）

- 文件：`themes/sunny-resonance-77.json`, `terminal/sunny-resonance-77.json`
- `base`: **light**
- `--background`: `#F8F6EF`

### Core

| Token | 色值 |
|---|---|
| `--background` | `#F8F6EF` |
| `--editor-surface` | `#FCFBF6` |
| `--foreground` | `#30443F` |
| `--card` | `#FFFFFF` |
| `--card-foreground` | `#30443F` |
| `--popover` | `#FFFFFF` |
| `--popover-foreground` | `#30443F` |
| `--primary` | `#3A7769` |
| `--primary-foreground` | `#F8FBF7` |
| `--secondary` | `#E9EFE8` |
| `--secondary-foreground` | `#30443F` |
| `--muted` | `#E7EDEA` |
| `--muted-foreground` | `#5E6E68` |
| `--accent` | `#D7E5DC` |
| `--accent-foreground` | `#223430` |
| `--border` | `#D0DDD4` |
| `--floating-border` | `#BECFC5` |
| `--menu-separator` | `#E1E9E3` |
| `--input` | `#FFFFFF` |
| `--ring` | `#71B6A1` |
| `--text-link` | `#2F6659` |
| `--theme-accent-foreground` | `#F8FBF7` |
| `--editor-selection` | `#CEE4D9` |

### Sidebar

| Token | 色值 |
|---|---|
| `--sidebar` | `#E9EFE8` |
| `--sidebar-foreground` | `#30443F` |
| `--sidebar-primary` | `#3A7769` |
| `--sidebar-primary-foreground` | `#F8FBF7` |
| `--sidebar-accent` | `#D7E5DC` |
| `--sidebar-accent-foreground` | `#223430` |
| `--sidebar-border` | `#D0DDD4` |
| `--sidebar-ring` | `#71B6A1` |

### Worktree sidebar

| Token | 色值 |
|---|---|
| `--worktree-sidebar` | `#E9EFE8` |
| `--worktree-sidebar-foreground` | `#30443F` |
| `--worktree-sidebar-accent` | `#D7E5DC` |
| `--worktree-sidebar-accent-foreground` | `#223430` |
| `--worktree-sidebar-border` | `#D0DDD4` |
| `--worktree-sidebar-section-divider` | `#D6E1DA` |
| `--worktree-sidebar-ring` | `#71B6A1` |
| `--worktree-sidebar-active` | `#B87B39` |
| `--worktree-sidebar-active-border` | `#D0DDD4` |

### Tab

| Token | 色值 |
|---|---|
| `--tab-bar` | `#F1F3EC` |
| `--tab-active` | `#FFFFFF` |
| `--tab-active-foreground` | `#30443F` |

### Chat

| Token | 色值 |
|---|---|
| `--chat-user-message` | `#E4EFE9` |
| `--chat-bold-foreground` | `#223430` |
| `--chat-muted-foreground` | `#5E6E68` |
| `--chat-inline-code` | `#EFF3EC` |
| `--chat-inline-code-foreground` | `#356F62` |
| `--chat-inline-code-border` | `#D6E1DA` |
| `--chat-code-block` | `#F1F4EC` |
| `--chat-selection` | `#CEE4D9` |
| `--chat-selection-foreground` | `#223430` |

### Git / Diff

| Token | 色值 |
|---|---|
| `--diff-added` | `#2E6B57` |
| `--diff-added-background` | `#E4EDE6` |
| `--diff-added-emphasis` | `#D3E3D8` |
| `--diff-added-gutter` | `#2E6B57` |
| `--diff-removed` | `#A8454B` |
| `--diff-removed-background` | `#F4E3E2` |
| `--diff-removed-emphasis` | `#ECCFCE` |
| `--diff-removed-gutter` | `#A8454B` |
| `--git-decoration-added` | `#2E6B57` |
| `--git-decoration-modified` | `#8F5A1C` |
| `--git-decoration-deleted` | `#B84F55` |
| `--git-decoration-renamed` | `#3A6EA5` |
| `--git-decoration-untracked` | `#3A7769` |
| `--git-decoration-copied` | `#6F4E9E` |
| `--git-decoration-ignored` | `#8A9A93` |

### Chart

| Token | 色值 |
|---|---|
| `--chart-1` | `#478E80` |
| `--chart-2` | `#E5AC63` |
| `--chart-3` | `#6F4E9E` |
| `--chart-4` | `#B84F55` |
| `--chart-5` | `#3A6EA5` |

### Badge

| Token | 色值 |
|---|---|
| `--host-badge` | `#FBEEDB` |
| `--host-badge-foreground` | `#8A561A` |

### Split

| Token | 色值 |
|---|---|
| `--split-divider` | `#E1E9E3` |
| `--split-divider-hover` | `#C6D6CD` |

### 对比度（相对 `--background`）

| 用途 | Token | 值 | 对比度 |
|---|---|---|---|
| 正文 | `--foreground` | `#30443F` | 9.59 : 1 |
| 次级文字 | `--muted-foreground` | `#5E6E68` | 4.97 : 1 |
| 链接 | `--text-link` | `#2F6659` | 6.13 : 1 |
| 主色（作文字） | `--primary` | `#3A7769` | 4.83 : 1 |
| Chat 次级 | `--chat-muted-foreground` | `#5E6E68` | 4.97 : 1 |
| 侧栏文字 | `--sidebar-foreground` | `#30443F` | 9.59 : 1 |
| 主按钮文字 / 填充 | `--primary-foreground` on `--primary` | `#F8FBF7` | 5.01 : 1 |

### 终端 ANSI

| Key | 色值 |
|---|---|
| `background` | `#FBFAF4` |
| `foreground` | `#2E4038` |
| `cursor` | `#3A7769` |
| `cursorAccent` | `#FBFAF4` |
| `selectionBackground` | `#CEE4D9` |
| `selectionForeground` | `#223430` |
| `black` | `#5E6E68` |
| `red` | `#B24A50` |
| `green` | `#356F60` |
| `yellow` | `#8F5A1C` |
| `blue` | `#3A6EA5` |
| `magenta` | `#6F4E9E` |
| `cyan` | `#2F7F72` |
| `white` | `#8A9A93` |
| `brightBlack` | `#748781` |
| `brightRed` | `#9C3F45` |
| `brightGreen` | `#2C6156` |
| `brightYellow` | `#7D4E15` |
| `brightBlue` | `#2F5C8E` |
| `brightMagenta` | `#5E4A85` |
| `brightCyan` | `#286B60` |
| `brightWhite` | `#2E4038` |
| `bold` | `#223430` |
