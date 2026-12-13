# 颜色与 Token 参考

两套主题的完整 Token 与终端 ANSI 色值。所有色值为 6 位十六进制，可直接复用到其它个人工具。整体观感见 `docs/shots/compare.png`。

> 77 的配色取样自 77 的角色头像（奶油底、尘玫瑰发色、蜜金星火、暖褐、橄榄裙）。

## 33 · Crimson Logic（深色）

- 文件：`themes/crimson-logic-33.json`, `terminal/crimson-logic-33.json`
- `base`: **dark**
- `--background`: `#212734`

### Core

| Token | 色值 |
|---|---|
| `--background` | `#212734` |
| `--editor-surface` | `#212734` |
| `--foreground` | `#E3E6EE` |
| `--card` | `#273040` |
| `--card-foreground` | `#E3E6EE` |
| `--popover` | `#2B3444` |
| `--popover-foreground` | `#E3E6EE` |
| `--primary` | `#A24A5D` |
| `--primary-foreground` | `#F7EDEF` |
| `--secondary` | `#2D3444` |
| `--secondary-foreground` | `#D7DBE5` |
| `--muted` | `#2A3142` |
| `--muted-foreground` | `#9AA4B5` |
| `--accent` | `#3B2E39` |
| `--accent-foreground` | `#E9E3E8` |
| `--border` | `#38414F` |
| `--floating-border` | `#434D5E` |
| `--menu-separator` | `#2C3442` |
| `--input` | `#283040` |
| `--ring` | `#C46B80` |
| `--text-link` | `#DB9FB0` |
| `--theme-accent-foreground` | `#F7EDEF` |
| `--editor-selection` | `#453440` |

### Sidebar

| Token | 色值 |
|---|---|
| `--sidebar` | `#1E2431` |
| `--sidebar-foreground` | `#C6CBD8` |
| `--sidebar-primary` | `#A24A5D` |
| `--sidebar-primary-foreground` | `#F7EDEF` |
| `--sidebar-accent` | `#3A2D37` |
| `--sidebar-accent-foreground` | `#EFE7EB` |
| `--sidebar-border` | `#2C3342` |
| `--sidebar-ring` | `#C46B80` |

### Worktree sidebar

| Token | 色值 |
|---|---|
| `--worktree-sidebar` | `#1E2431` |
| `--worktree-sidebar-foreground` | `#C6CBD8` |
| `--worktree-sidebar-accent` | `#3A2D37` |
| `--worktree-sidebar-accent-foreground` | `#EFE7EB` |
| `--worktree-sidebar-border` | `#2C3342` |
| `--worktree-sidebar-section-divider` | `#2C3342` |
| `--worktree-sidebar-ring` | `#C46B80` |
| `--worktree-sidebar-active` | `#DB9FB0` |
| `--worktree-sidebar-active-border` | `#463342` |

### Tab

| Token | 色值 |
|---|---|
| `--tab-bar` | `#1C212D` |
| `--tab-active` | `#273040` |
| `--tab-active-foreground` | `#E3E6EE` |

### Chat

| Token | 色值 |
|---|---|
| `--chat-user-message` | `#3A2C37` |
| `--chat-bold-foreground` | `#F2F4F8` |
| `--chat-muted-foreground` | `#9AA4B5` |
| `--chat-inline-code` | `#2A2330` |
| `--chat-inline-code-foreground` | `#E0A7B4` |
| `--chat-inline-code-border` | `#463342` |
| `--chat-code-block` | `#252C3A` |
| `--chat-selection` | `#453440` |
| `--chat-selection-foreground` | `#F4F1F4` |

### Git / Diff

| Token | 色值 |
|---|---|
| `--diff-added` | `#8FB69F` |
| `--diff-added-background` | `#28362C` |
| `--diff-added-emphasis` | `#324438` |
| `--diff-added-gutter` | `#8FB69F` |
| `--diff-removed` | `#E58A92` |
| `--diff-removed-background` | `#3A2B33` |
| `--diff-removed-emphasis` | `#4A343E` |
| `--diff-removed-gutter` | `#E58A92` |
| `--git-decoration-added` | `#8FB69F` |
| `--git-decoration-modified` | `#C9AA82` |
| `--git-decoration-deleted` | `#E58A92` |
| `--git-decoration-renamed` | `#9FB0D0` |
| `--git-decoration-untracked` | `#8FB69F` |
| `--git-decoration-copied` | `#B3A6D3` |
| `--git-decoration-ignored` | `#75808F` |

### Chart

| Token | 色值 |
|---|---|
| `--chart-1` | `#D19AA8` |
| `--chart-2` | `#9FB0D0` |
| `--chart-3` | `#C9AA82` |
| `--chart-4` | `#8FB69F` |
| `--chart-5` | `#B3A6D3` |

### Badge

| Token | 色值 |
|---|---|
| `--host-badge` | `#3A2D37` |
| `--host-badge-foreground` | `#D8A3B2` |

### Split

| Token | 色值 |
|---|---|
| `--split-divider` | `#2C3442` |
| `--split-divider-hover` | `#434D5E` |

### 对比度（相对 `--background`）

| 用途 | Token | 值 | 对比度 |
|---|---|---|---|
| 正文 | `--foreground` | `#E3E6EE` | 11.98 : 1 |
| 次级文字 | `--muted-foreground` | `#9AA4B5` | 5.95 : 1 |
| 链接 | `--text-link` | `#DB9FB0` | 6.83 : 1 |
| 主色（作文字） | `--primary` | `#A24A5D` | 2.62 : 1 |
| 侧栏文字 | `--sidebar-foreground` | `#C6CBD8` | 9.21 : 1 |
| 主按钮文字 / 填充 | `--primary-foreground` on `--primary` | `#F7EDEF` | 4.99 : 1 |

### 终端 ANSI

| Key | 色值 |
|---|---|
| `background` | `#212734` |
| `foreground` | `#C9CEDA` |
| `cursor` | `#DB9FB0` |
| `cursorAccent` | `#212734` |
| `selectionBackground` | `#453440` |
| `selectionForeground` | `#F4F1F4` |
| `black` | `#2D3444` |
| `red` | `#E06C75` |
| `green` | `#7FB58A` |
| `yellow` | `#C9A86A` |
| `blue` | `#82A7D6` |
| `magenta` | `#B98ACB` |
| `cyan` | `#6FB0A6` |
| `white` | `#C9CEDA` |
| `brightBlack` | `#75808F` |
| `brightRed` | `#EC8089` |
| `brightGreen` | `#95C69E` |
| `brightYellow` | `#D9BC82` |
| `brightBlue` | `#97BAE2` |
| `brightMagenta` | `#C99CDA` |
| `brightCyan` | `#84C4B9` |
| `brightWhite` | `#F2F4F8` |
| `bold` | `#F2F4F8` |


---

## 77 · Sunny Resonance（浅色）

- 文件：`themes/sunny-resonance-77.json`, `terminal/sunny-resonance-77.json`
- `base`: **light**
- `--background`: `#FBF4EA`

### Core

| Token | 色值 |
|---|---|
| `--background` | `#FBF4EA` |
| `--editor-surface` | `#FEFAF4` |
| `--foreground` | `#3A2F33` |
| `--card` | `#FFFDF9` |
| `--card-foreground` | `#3A2F33` |
| `--popover` | `#FFFDF9` |
| `--popover-foreground` | `#3A2F33` |
| `--primary` | `#A94F63` |
| `--primary-foreground` | `#FFF6F7` |
| `--secondary` | `#F4E9DC` |
| `--secondary-foreground` | `#3A2F33` |
| `--muted` | `#F3E7DA` |
| `--muted-foreground` | `#756169` |
| `--accent` | `#F5D6DC` |
| `--accent-foreground` | `#5A2E3B` |
| `--border` | `#EADBCB` |
| `--floating-border` | `#DDCBB8` |
| `--menu-separator` | `#EFE0D0` |
| `--input` | `#FFFDF9` |
| `--ring` | `#C97F90` |
| `--text-link` | `#A2455C` |
| `--theme-accent-foreground` | `#FFF6F7` |
| `--editor-selection` | `#F6D7DE` |

### Sidebar

| Token | 色值 |
|---|---|
| `--sidebar` | `#F4E9DC` |
| `--sidebar-foreground` | `#3A2F33` |
| `--sidebar-primary` | `#A94F63` |
| `--sidebar-primary-foreground` | `#FFF6F7` |
| `--sidebar-accent` | `#F6D7DE` |
| `--sidebar-accent-foreground` | `#5A2E3B` |
| `--sidebar-border` | `#E7D7C5` |
| `--sidebar-ring` | `#C97F90` |

### Worktree sidebar

| Token | 色值 |
|---|---|
| `--worktree-sidebar` | `#F4E9DC` |
| `--worktree-sidebar-foreground` | `#3A2F33` |
| `--worktree-sidebar-accent` | `#F6D7DE` |
| `--worktree-sidebar-accent-foreground` | `#5A2E3B` |
| `--worktree-sidebar-border` | `#E7D7C5` |
| `--worktree-sidebar-section-divider` | `#EADBCB` |
| `--worktree-sidebar-ring` | `#C97F90` |
| `--worktree-sidebar-active` | `#B87B39` |
| `--worktree-sidebar-active-border` | `#E7D7C5` |

### Tab

| Token | 色值 |
|---|---|
| `--tab-bar` | `#F6EDE2` |
| `--tab-active` | `#FFFDF9` |
| `--tab-active-foreground` | `#3A2F33` |

### Chat

| Token | 色值 |
|---|---|
| `--chat-user-message` | `#F7DEE3` |
| `--chat-bold-foreground` | `#2E2429` |
| `--chat-muted-foreground` | `#756169` |
| `--chat-inline-code` | `#F6E7E9` |
| `--chat-inline-code-foreground` | `#A2455C` |
| `--chat-inline-code-border` | `#EED4D6` |
| `--chat-code-block` | `#F6EEE3` |
| `--chat-selection` | `#F6D7DE` |
| `--chat-selection-foreground` | `#5A2E3B` |

### Git / Diff

| Token | 色值 |
|---|---|
| `--diff-added` | `#2F6B4A` |
| `--diff-added-background` | `#E4EFE6` |
| `--diff-added-emphasis` | `#D3E5D8` |
| `--diff-added-gutter` | `#2F6B4A` |
| `--diff-removed` | `#A8434E` |
| `--diff-removed-background` | `#F5E3E2` |
| `--diff-removed-emphasis` | `#ECCFCE` |
| `--diff-removed-gutter` | `#A8434E` |
| `--git-decoration-added` | `#2F6B4A` |
| `--git-decoration-modified` | `#8E5F18` |
| `--git-decoration-deleted` | `#B0434E` |
| `--git-decoration-renamed` | `#3A6A9A` |
| `--git-decoration-untracked` | `#A94F63` |
| `--git-decoration-copied` | `#7E5E8E` |
| `--git-decoration-ignored` | `#9A8672` |

### Chart

| Token | 色值 |
|---|---|
| `--chart-1` | `#A94F63` |
| `--chart-2` | `#C88A36` |
| `--chart-3` | `#7E5E8E` |
| `--chart-4` | `#3F7A5E` |
| `--chart-5` | `#3A6A9A` |

### Badge

| Token | 色值 |
|---|---|
| `--host-badge` | `#FBEBCF` |
| `--host-badge-foreground` | `#8E5F18` |

### Split

| Token | 色值 |
|---|---|
| `--split-divider` | `#EFE0D0` |
| `--split-divider-hover` | `#DECCB8` |

### 对比度（相对 `--background`）

| 用途 | Token | 值 | 对比度 |
|---|---|---|---|
| 正文 | `--foreground` | `#3A2F33` | 11.77 : 1 |
| 次级文字 | `--muted-foreground` | `#756169` | 5.24 : 1 |
| 链接 | `--text-link` | `#A2455C` | 5.43 : 1 |
| 主色（作文字） | `--primary` | `#A94F63` | 4.82 : 1 |
| 侧栏文字 | `--sidebar-foreground` | `#3A2F33` | 11.77 : 1 |
| 主按钮文字 / 填充 | `--primary-foreground` on `--primary` | `#FFF6F7` | 4.96 : 1 |

### 终端 ANSI

| Key | 色值 |
|---|---|
| `background` | `#FEFAF4` |
| `foreground` | `#3A2F33` |
| `cursor` | `#A94F63` |
| `cursorAccent` | `#FEFAF4` |
| `selectionBackground` | `#F6D7DE` |
| `selectionForeground` | `#5A2E3B` |
| `black` | `#6F5E57` |
| `red` | `#B0434E` |
| `green` | `#3A7052` |
| `yellow` | `#8E5F18` |
| `blue` | `#3A6A9A` |
| `magenta` | `#7E5E8E` |
| `cyan` | `#2F7F72` |
| `white` | `#75655F` |
| `brightBlack` | `#8A766B` |
| `brightRed` | `#9C3A45` |
| `brightGreen` | `#326049` |
| `brightYellow` | `#7D5214` |
| `brightBlue` | `#315B86` |
| `brightMagenta` | `#6C4F7C` |
| `brightCyan` | `#286B60` |
| `brightWhite` | `#2E2429` |
| `bold` | `#2E2429` |
