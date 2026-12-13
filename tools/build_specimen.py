#!/usr/bin/env python3
"""Render a token-accurate theme specimen HTML for visual review.

Reads the plugin's own theme/terminal JSON and emits a standalone HTML page whose
colors come straight from the theme tokens, laid out like an Orca window (activity
rail, sidebar with an active + idle sessions, tabbed chat, code editor, git diff,
command palette, terminal with ANSI, status bar). It is a design specimen for review,
not a screenshot of the running app.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def token_color(token_colors, *scopes):
    want = set(scopes)
    for rule in token_colors:
        s = rule["scope"]
        if isinstance(s, str):
            s = [s]
        if want & set(s):
            return rule["settings"].get("foreground", "inherit")
    return "inherit"


def code_line(num, spans, sel=False):
    inner = "".join(spans)
    cls = "l sel" if sel else "l"
    return f'<div class="{cls}">{inner}</div>'


def sp(color_var, text):
    # text already HTML-escaped by caller; preserve spaces with white-space:pre on parent
    return f'<span style="color:var({color_var})">{text}</span>'


def specimen(theme_path, terminal_path, title, subtitle, keynote, initial):
    t = load(theme_path)
    term = load(terminal_path)["terminal"]
    toks = t["tokens"]
    tc = t.get("tokenColors", [])
    a = term

    cm = token_color(tc, "comment")
    kw = token_color(tc, "keyword", "keyword.control")
    st = token_color(tc, "string")
    nm = token_color(tc, "constant.numeric")
    fn = token_color(tc, "entity.name.function", "meta.function-call")
    ty = token_color(tc, "entity.name.type", "support.class")
    vr = token_color(tc, "variable", "variable.other")
    pu = token_color(tc, "punctuation", "keyword.operator")

    css_vars = "\n".join(f"  {k}: {v};" for k, v in toks.items())
    dark = t["base"] == "dark"
    shadow = "0 10px 30px rgba(0,0,0,.35)" if dark else "0 10px 30px rgba(20,40,30,.14)"

    # syntax spans
    def S(var, txt):
        return f'<span style="color:{var}">{txt}</span>'

    py = [
        code_line(1, [S(kw, "def"), " ", S(fn, "load"), S(pu, "("), S(vr, "path"), S(pu, ":"), " ", S(ty, "str"), S(pu, ")"), " ", S(pu, "-&gt;"), " ", S(ty, "DataFrame"), S(pu, ":")]),
        code_line(2, ["    ", S(cm, "# read once, validate, then coerce")]),
        code_line(3, ["    ", S(vr, "df"), " ", S(pu, "="), " ", S(fn, "scan_parquet"), S(pu, "("), S(st, 'f"{path}/*.parquet"'), S(pu, ")")]),
        code_line(4, ["    ", S(kw, "return"), " ", S(vr, "df"), S(pu, "."), S(fn, "with_columns"), S(pu, "("), S(vr, "pl"), S(pu, "."), S(fn, "col"), S(pu, "("), S(st, '"amt"'), S(pu, ")."), S(fn, "cast"), S(pu, "("), S(nm, "64"), S(pu, "))")]),
    ]
    sql = [
        code_line(1, [S(kw, "WITH"), " ", S(vr, "rev"), " ", S(kw, "AS"), " ", S(pu, "(")]),
        code_line(2, ["  ", S(kw, "SELECT"), " ", S(vr, "plant"), S(pu, ","), " ", S(fn, "SUM"), S(pu, "("), S(vr, "amount"), S(pu, ")"), " ", S(kw, "AS"), " ", S(vr, "total")]),
        code_line(3, ["  ", S(kw, "FROM"), " ", S(ty, "gl_entries")], sel=True),
        code_line(4, ["  ", S(kw, "WHERE"), " ", S(vr, "period"), " ", S(pu, "="), " ", S(st, "'2026-11'")]),
        code_line(5, ["  ", S(kw, "GROUP BY"), " ", S(vr, "plant")]),
        code_line(6, [S(pu, ")")]),
        code_line(7, [S(kw, "SELECT"), " ", S(vr, "plant"), S(pu, ","), " ", S(vr, "total"), S(pu, ","), "  ", S(cm, "-- margin")]),
        code_line(8, ["  ", S(vr, "total"), " ", S(pu, "/"), " ", S(nm, "1e6"), " ", S(kw, "AS"), " ", S(vr, "total_m")]),
        code_line(9, [S(kw, "FROM"), " ", S(vr, "rev")]),
        code_line(10, [S(kw, "ORDER BY"), " ", S(vr, "total"), " ", S(kw, "DESC"), S(pu, ";")]),
    ]
    py_block = "".join(py)
    sql_block = "".join(sql)

    ansi = ""
    for k in ["black","red","green","yellow","blue","magenta","cyan","white",
              "brightRed","brightGreen","brightYellow","brightBlue","brightMagenta","brightCyan"]:
        ansi += f'<span style="color:{a[k]}">■</span>'

    page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
:root {{
{css_vars}
  --cm:{cm}; --kw:{kw}; --st:{st}; --nm:{nm}; --fn:{fn}; --ty:{ty}; --vr:{vr}; --pu:{pu};
  --sans:"Segoe UI", -apple-system, system-ui, sans-serif;
  --mono:Consolas, "SFMono-Regular", Menlo, monospace;
}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1680px;height:1050px;overflow:hidden;background:var(--background);color:var(--foreground);font-family:var(--sans);font-size:13px;-webkit-font-smoothing:antialiased}}
.app{{display:flex;flex-direction:column;height:1050px}}
.header{{display:flex;align-items:center;gap:10px;padding:9px 16px;border-bottom:1px solid var(--border)}}
.logo{{width:22px;height:22px;border-radius:6px;background:var(--primary);display:grid;place-items:center;color:var(--primary-foreground);font-weight:700;font-size:11px}}
.h-title{{font-weight:600;font-size:13px}}
.h-sub{{color:var(--muted-foreground);font-size:12px;margin-left:14px}}
.swatches{{display:flex;gap:6px;margin-left:auto}}
.sw{{width:16px;height:16px;border-radius:4px;border:1px solid var(--border)}}
.body{{display:flex;flex:1;min-height:0}}
.rail{{width:48px;background:var(--sidebar);border-right:1px solid var(--sidebar-border);display:flex;flex-direction:column;align-items:center;gap:12px;padding:12px 0}}
.ic{{width:28px;height:28px;border-radius:7px;display:grid;place-items:center;color:var(--muted-foreground);font-size:14px}}
.ic.on{{background:var(--sidebar-accent);color:var(--sidebar-accent-foreground)}}
.sidebar{{width:282px;background:var(--sidebar);border-right:1px solid var(--sidebar-border);display:flex;flex-direction:column}}
.sb-head{{display:flex;align-items:center;gap:8px;padding:13px 14px 9px;font-weight:600;color:var(--sidebar-foreground)}}
.search{{margin:0 12px 10px;display:flex;align-items:center;gap:6px;background:var(--input);border:1px solid var(--sidebar-border);border-radius:7px;padding:6px 10px;color:var(--muted-foreground);font-size:12px}}
.sess{{position:relative;padding:9px 14px 9px 16px;border-left:3px solid transparent;color:var(--sidebar-foreground)}}
.sess .name{{font-weight:600;font-size:13px}}
.sess .meta{{color:var(--muted-foreground);font-size:11px;margin-top:2px}}
.sess.active{{background:var(--sidebar-accent);border-left-color:var(--worktree-sidebar-active)}}
.sess.active .name{{color:var(--sidebar-accent-foreground)}}
.sb-foot{{margin-top:auto;padding:12px;border-top:1px solid var(--sidebar-border);display:flex;flex-direction:column;gap:8px}}
.btn{{border:none;border-radius:7px;padding:8px 12px;font-size:12px;font-weight:600;font-family:inherit}}
.btn-p{{background:var(--primary);color:var(--primary-foreground)}}
.btn-g{{background:transparent;color:var(--foreground);border:1px solid var(--border);font-weight:500}}
.main{{flex:1;display:flex;min-width:0}}
/* chat */
.chat{{width:540px;display:flex;flex-direction:column;border-right:1px solid var(--border);min-width:0}}
.tabs{{display:flex;align-items:center;gap:2px;background:var(--tab-bar);padding:7px 10px 0;border-bottom:1px solid var(--border)}}
.tab{{padding:7px 15px;border-radius:8px 8px 0 0;font-size:12px;color:var(--muted-foreground)}}
.tab.active{{background:var(--tab-active);color:var(--tab-active-foreground);font-weight:600}}
.msgs{{flex:1;overflow:hidden;padding:18px 18px;display:flex;flex-direction:column;gap:13px}}
.who{{display:flex;align-items:center;gap:8px;font-size:12px;color:var(--muted-foreground);margin-bottom:5px}}
.dot{{width:9px;height:9px;border-radius:50%;background:var(--primary)}}
.user{{align-self:flex-end;max-width:82%;background:var(--chat-user-message);color:var(--foreground);padding:10px 14px;border-radius:12px;line-height:1.55}}
.assistant{{line-height:1.62}}
.assistant b{{color:var(--chat-bold-foreground);font-weight:700}}
.muted{{color:var(--chat-muted-foreground)}}
code.inline{{background:var(--chat-inline-code);color:var(--chat-inline-code-foreground);border:1px solid var(--chat-inline-code-border);border-radius:5px;padding:1px 5px;font-family:var(--mono);font-size:12px}}
.prewrap{{background:var(--chat-code-block);border:1px solid var(--border);border-radius:9px;padding:10px 12px;font-family:var(--mono);font-size:12px;line-height:1.62;margin-top:8px;white-space:pre;overflow:hidden}}
.diff{{border:1px solid var(--border);border-radius:9px;overflow:hidden;margin-top:9px;font-family:var(--mono);font-size:12px;white-space:pre}}
.diff .row{{padding:3px 12px 3px 30px;position:relative}}
.diff .row .ln{{position:absolute;left:8px;color:var(--muted-foreground);opacity:.8}}
.add{{background:var(--diff-added-background)}}
.rem{{background:var(--diff-removed-background)}}
.add .g{{color:var(--diff-added)}} .rem .g{{color:var(--diff-removed)}}
.composer{{padding:12px 16px;border-top:1px solid var(--border)}}
.input{{display:flex;align-items:center;gap:8px;background:var(--input);border:1px solid var(--border);border-radius:10px;padding:10px 12px;color:var(--muted-foreground)}}
.chip{{margin-left:auto;background:var(--secondary);color:var(--secondary-foreground);border-radius:6px;padding:3px 9px;font-size:11px}}
/* right column: editor + terminal */
.right{{flex:1;display:flex;flex-direction:column;min-width:0}}
.ed{{flex:1;display:flex;flex-direction:column;background:var(--editor-surface);min-height:0}}
.ed-head{{display:flex;align-items:center;gap:8px;padding:9px 16px;border-bottom:1px solid var(--border);font-size:12px;color:var(--muted-foreground)}}
.ed-head .file{{color:var(--foreground);font-weight:600}}
.code{{font-family:var(--mono);font-size:12.5px;line-height:1.7;padding:12px 0;flex:1;overflow:hidden;counter-reset:ln}}
.code .l{{display:block;position:relative;white-space:pre;padding:0 16px 0 52px;counter-increment:ln}}
.code .l::before{{position:absolute;left:0;width:38px;text-align:right;content:counter(ln);color:var(--muted-foreground);opacity:.7}}
.code .sel{{background:var(--editor-selection)}}
.palette{{margin:0 16px 14px;background:var(--popover);border:1px solid var(--floating-border);border-radius:10px;overflow:hidden;box-shadow:{shadow}}}
.pal-in{{padding:9px 12px;border-bottom:1px solid var(--menu-separator);color:var(--muted-foreground);font-size:12px;white-space:pre}}
.pal-it{{display:flex;align-items:center;gap:8px;padding:8px 12px;font-size:12px}}
.pal-it.sel{{background:var(--accent);color:var(--accent-foreground)}}
.kbd{{margin-left:auto;color:var(--muted-foreground);border:1px solid var(--border);border-radius:4px;padding:0 6px;font-size:10px}}
.term{{height:246px;display:flex;flex-direction:column;background:{a['background']};border-top:1px solid var(--border)}}
.term .ed-head{{border-bottom:1px solid color-mix(in srgb,{a['foreground']} 16%,transparent);color:{a['foreground']};opacity:.9}}
.term-body{{padding:11px 16px;font-family:var(--mono);font-size:12.5px;line-height:1.66;white-space:pre;overflow:hidden}}
.status{{display:flex;align-items:center;gap:16px;padding:6px 16px;border-top:1px solid var(--border);font-size:11px;color:var(--muted-foreground);background:var(--tab-bar)}}
.s-dot{{display:inline-flex;align-items:center;gap:5px}}
.s-dot i{{width:8px;height:8px;border-radius:50%;display:inline-block}}
.link{{color:var(--text-link)}}
.badge{{background:var(--host-badge);color:var(--host-badge-foreground);border-radius:5px;padding:1px 8px;font-size:11px}}
.ok{{background:var(--diff-added)}} .warn{{background:var(--diff-removed)}} .errc{{background:var(--diff-removed)}}
</style></head><body><div class="app">
 <div class="header">
   <div class="logo">&#9671;</div>
   <div class="h-title">{title}</div>
   <div class="h-sub">{subtitle}</div>
   <div class="swatches">
     <div class="sw" style="background:var(--background)"></div>
     <div class="sw" style="background:var(--primary)"></div>
     <div class="sw" style="background:var(--accent)"></div>
     <div class="sw" style="background:var(--muted-foreground)"></div>
   </div>
 </div>
 <div class="body">
   <div class="rail"><div class="ic on">&#9636;</div><div class="ic">&#9672;</div><div class="ic">&#8801;</div><div class="ic">&#9639;</div><div class="ic">&#9637;</div><div class="ic">&#9635;</div></div>
   <div class="sidebar">
     <div class="sb-head">Sessions <span class="badge" style="margin-left:auto">{keynote}</span></div>
     <div class="search">&#128269; Search sessions&#8230;</div>
     <div class="sess active"><div class="name">ingest.pipeline</div><div class="meta">main &#183; running &#183; 2m</div></div>
     <div class="sess"><div class="name">fx-revaluation</div><div class="meta">main &#183; idle &#183; 1h</div></div>
     <div class="sess"><div class="name">vwap backtest</div><div class="meta">feat/vwap &#183; idle &#183; 3h</div></div>
     <div class="sess"><div class="name">cost-model.xlsx</div><div class="meta">main &#183; idle &#183; yesterday</div></div>
     <div class="sb-foot"><button class="btn btn-p">+ New session</button><button class="btn btn-g">Open folder</button></div>
   </div>
   <div class="main">
     <div class="chat">
       <div class="tabs"><div class="tab active">chat</div><div class="tab">report.sql</div><div class="tab">notes.md</div><div class="tab">+</div></div>
       <div class="msgs">
         <div class="who"><span class="dot"></span> assistant &#183; 14:22</div>
         <div class="assistant">Rebuilt the <b>ingest pipeline</b> against the new schema. The FK change to
           <code class="inline">orders.customer_id</code> is the only breaking edit; everything else is additive,
           so the migration runs cleanly in one pass.
           <div class="prewrap">{py_block}</div>
           <div class="diff">
             <div class="row rem"><span class="ln">11</span><span class="g">-</span>   join(cust, "customer")</div>
             <div class="row add"><span class="ln">11</span><span class="g">+</span>   join(cust, "customer_id", how="left")</div>
           </div>
         </div>
         <div class="user">Run the migration on staging and show me the diff.</div>
         <div class="assistant muted">Applying to <b>staging</b> &#183; validating row counts&#8230;</div>
       </div>
       <div class="composer"><div class="input">Ask anything, or type / for commands&#8230; <span class="chip">main</span></div></div>
     </div>
     <div class="right">
       <div class="ed">
         <div class="ed-head"><span class="file">report.sql</span><span>&#183; 42 lines</span><span style="margin-left:auto" class="link">SQL</span></div>
         <div class="code">{sql_block}</div>
         <div class="palette">
           <div class="pal-in">&#8250; filter sessions&#8230;</div>
           <div class="pal-it sel">&#9656; Go to file <span class="kbd">&#8984;P</span></div>
           <div class="pal-it">&#9656; Run command <span class="kbd">&#8984;&#8679;P</span></div>
           <div class="pal-it">&#9656; Switch theme</div>
         </div>
       </div>
       <div class="term">
         <div class="ed-head"><span class="file" style="color:{a['foreground']}">terminal</span><span style="margin-left:auto">zsh</span></div>
         <div class="term-body"><span style="color:{a['green']}">&#10132;</span> <span style="color:{a['blue']}">ingest</span> <span style="color:{a['foreground']}">pytest -q</span>
<span style="color:{a['brightGreen']}">32 passed</span><span style="color:{a['foreground']}">, </span><span style="color:{a['yellow']}">1 warning</span><span style="color:{a['foreground']}"> in 4.21s</span>
<span style="color:{a['brightBlack']}"># warning: deprecated FK name</span>
<span style="color:{a['green']}">&#10132;</span> <span style="color:{a['blue']}">ingest</span> <span style="color:{a['foreground']}">git status</span>
<span style="color:{a['red']}">deleted:</span>   legacy/join.sql
<span style="color:{a['green']}">modified:</span>  report.sql
{ansi}</div>
       </div>
     </div>
   </div>
 </div>
 <div class="status">
   <span class="s-dot"><i class="ok"></i> build ok</span>
   <span class="s-dot"><i class="warn"></i> 2 warnings</span>
   <span class="s-dot"><i class="errc"></i> 0 errors</span>
   <span class="link">docs/staging-migration</span>
   <span style="margin-left:auto">UTF-8 &#183; LF &#183; {title}</span>
 </div>
</div></body></html>"""
    return page


def main():
    out = ROOT / "docs" / "shots"
    out.mkdir(parents=True, exist_ok=True)
    jobs = [
        ("themes/crimson-logic-33.json", "terminal/crimson-logic-33.json",
         "33 &#183; Crimson Logic", "crimson logic &#8212; dark &#183; wine &#215; indigo &#215; silver", "33", "33", "specimen-33.html"),
        ("themes/sunny-resonance-77.json", "terminal/sunny-resonance-77.json",
         "77 &#183; Sunny Resonance", "sunny resonance &#8212; light &#183; cream &#215; mint &#215; mandarin", "77", "77", "specimen-77.html"),
    ]
    for th, tm, title, sub, key, initial, fn in jobs:
        (out / fn).write_text(specimen(th, tm, title, sub, key, initial), encoding="utf-8")
        print("wrote", out / fn)


if __name__ == "__main__":
    main()
