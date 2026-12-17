"""Offline color proof, not an Orca screenshot. Windows + Pillow, docs only."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SHOTS = ROOT / 'docs/shots'


def read(path):
    return json.loads((ROOT / path).read_text('utf-8'))


def luminance(color):
    channels = [v / 255 for v in bytes.fromhex(color[1:])]
    return sum(w * (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4)
               for v, w in zip(channels, (.2126, .7152, .0722)))


def contrast(a, b):
    low, high = sorted(map(luminance, (a, b)))
    return (high + .05) / (low + .05)


def proof(title, theme, terminal):
    t = {k[2:]: v for k, v in theme['tokens'].items()}
    a = terminal['terminal']
    rules = theme['tokenColors']
    pairs = [('foreground', 'background'), ('muted-foreground', 'background'),
             ('foreground', 'chat-user-message'), ('text-link', 'background'),
             ('worktree-sidebar-foreground', 'worktree-sidebar-active'),
             ('primary-foreground', 'primary'), ('host-badge-foreground', 'host-badge'),
             ('chat-inline-code-foreground', 'chat-inline-code'), ('accent-foreground', 'accent'),
             ('tab-active-foreground', 'tab-active'), ('tab-inactive-foreground', 'tab-inactive'),
             ('chat-selection-foreground', 'chat-selection'), ('muted-foreground', 'sidebar'),
             ('muted-foreground', 'worktree-sidebar-active'), ('diff-added', 'diff-added-background'),
             ('diff-removed', 'diff-removed-background')]
    ratios = [contrast(t[x], t[y]) for x, y in pairs]
    syntax = min(contrast(s['settings']['foreground'], t[b]) for s in rules
                 for b in ('editor-surface', 'editor-selection', 'chat-code-block'))
    ansi = min(contrast(value, a['background']) for k, value in a.items()
               if k not in ('background', 'cursorAccent', 'selectionBackground', 'selectionForeground'))
    assert min(*ratios, syntax, ansi) >= 4.5, (title, ratios, syntax, ansi)
    print(title, 'body / secondary / minimum / syntax / terminal',
          *[round(x, 2) for x in (*ratios[:2], min(ratios), syntax, ansi)])
    image = Image.new('RGB', (656, 330), t['background'])
    d = ImageDraw.Draw(image)

    def box(bounds, key):
        d.rectangle(bounds, fill=t.get(key, key))

    def text(x, y, value, color='foreground', size=16, font='msyh.ttc'):
        face = ImageFont.truetype(font, size)
        d.text((x, y), value, font=face, fill=t.get(color, color), anchor='lt')
        return x + d.textlength(value, font=face)

    box((0, 0, 655, 48), 'tab-bar')
    text(18, 14, title, 'foreground', 20, 'msyhbd.ttc')
    for i, k in enumerate(('primary', 'worktree-sidebar-active', 'text-link', 'muted-foreground')):
        box((533 + i*26, 16, 550 + i*26, 32), k)
    box((0, 49, 166, 329), 'sidebar')
    text(16, 72, '工作区    /    03', 'muted-foreground', 14)
    box((8, 103, 157, 144), 'worktree-sidebar-active')
    box((8, 103, 10, 144), 'worktree-sidebar-active-border')
    text(22, 115, '月度分析', 'worktree-sidebar-foreground')
    text(22, 164, '数据核对', 'sidebar-foreground')
    text(22, 204, '会议记录', 'sidebar-foreground')
    box((16, 270, 147, 308), 'primary')
    text(38, 281, '＋ 新建会话', 'primary-foreground', 15)
    text(188, 70, '经营简报', 'chat-bold-foreground', 18, 'msyhbd.ttc')
    text(524, 72, '今天   09:30', 'muted-foreground', 14)
    text(188, 110, '本月交付 12,480 件，环比增长 6.2%。')
    text(188, 145, '查看明细', 'text-link', 15)
    box((399, 142, 632, 182), 'chat-user-message')
    text(416, 153, '按项目拆分，再核对一次。')
    box((188, 201, 632, 265), 'chat-code-block')
    x = 201
    for word, scope in [('SELECT ', 'keyword'), ('sum', 'entity.name.function'), ('(qty) ', 'variable'), ('FROM ', 'keyword'), ('orders', 'variable')]:
        color = next(rule['settings']['foreground'] for rule in rules if scope in rule['scope'])
        x = text(x, 214, word, color, 17, 'consola.ttf')
    text(201, 239, '$  24 checks passed', a['green'], 16, 'consola.ttf')
    for x, kind, label in [(188, 'added', '+  12,480'), (412, 'removed', '-  11,752')]:
        box((x, 280, x+219, 311), 'diff-'+kind+'-background')
        text(x+14, 288, label, 'diff-'+kind, 16, 'consola.ttf')
    return image


manifest = read('orca-plugin.json')['contributes']
apps = manifest['themes']
terms = {item['id']: item for item in manifest['terminalThemes']}
assert len(apps) == len(terms) == len(set(i['id'] for i in apps)) == 8
rows = (len(apps) + 1) // 2
sheet = Image.new('RGB', (1360, 16 + rows * 346), '#C9CACB')
doc = ['# 八套配色 · sRGB', '', '按顺序列出应用、语法和终端色值。']
for i, item in enumerate(apps):
    key, title = item['id'], item['title']
    theme, term = read(item['path']), read(terms[key]['path'])
    assert theme['base'] == term['mode']
    panel = proof(title, theme, term)
    panel.save(SHOTS / f'preview-{key}.png')
    sheet.paste(panel, (16 + i%2 * 672, 16 + i//2 * 346))
    t = theme['tokens']
    doc.extend(['', '## '+title, '', '正文 / 底色 %.2f:1，次级 / 底色 %.2f:1。' %
                tuple(contrast(t[k], t['--background']) for k in ('--foreground', '--muted-foreground')),
                '', '| Token | Hex |', '|---|---|'])
    for mapping in (t, {s['scope'][0]:s['settings']['foreground'] for s in theme['tokenColors']}, term['terminal']):
        doc.extend(f'| `{k}` | `{v}` |' for k, v in mapping.items())
sheet.save(SHOTS / 'compare.png')
(ROOT / 'docs/TOKENS.md').write_bytes(('\n'.join(doc)+'\n').encode())
