# Ning Themes · Orca 2.1 主题包

一次安装，八套应用主题与八套同名终端配色。适配 Orca 1.4.309 起，纯数据、无权限、无运行时依赖。

设置 → 插件 → 添加插件 → Git URL，粘贴 `https://github.com/jonjlhuang-blip/ning-orca-themes`。已安装旧版可直接更新。设置 → 外观，按明暗模式选择主题，终端也选择同名配色。33 和 77 沿用原 ID。

新增：**宁宁 · Aurora 晨雾（浅色）** 与 **宁宁 · Aurora 暮色（深色）**，参考 ArcMD 的低饱和空间色彩设计，并附同名终端配色。核心语言是空间人格化、内容中性化：外围用低饱和灰蓝、雾紫、灰青区分区域，正文保持中性高可读，用明度差建立层次，不做大面积紫色覆盖，明暗两套保持同一结构。

![八套配色样张，非实机截图](docs/shots/compare.png)

| 浅色 | 中深色 |
|---|---|
| 宁宁 · 雾蓝 — 冷纸、蓝灰墨 | 绯 · 绛霞 — 烟梅、杏铜 |
| 55 · 藤墨 — 藤灰、紫墨 | 33 · 绯红理性 — 靛灰、酒红 |
| 77 · 晴日共鸣 — 奶油、薄荷、蜜柑 | |
| 伯恩 · 报表纸 — 绿混白纸面、深绿链接 | |
| 宁宁 · Aurora 晨雾 — 灰蓝侧栏、雾紫强调 | 宁宁 · Aurora 暮色 — 深灰蓝、淡雾紫 |

伯恩配色参考 HTML 报表默认 `biel-vi.css`，保留纸面、绿阶、选区和分隔线，正文改用柔灰。个人适配，非官方发布，不含品牌资产。其他七套为原创。

[色值与对比度](docs/TOKENS.md) · [Orca 插件接口](https://github.com/stablyai/orca/blob/main/docs/reference/plugin-authoring.md)

预览是同一组示例内容的色值对照。Orca 控制字体、抗锯齿、透明度和具体控件布局。对比度按不透明 sRGB 色值计算，不代表全部运行状态。语法按 TextMate scope 匹配，实际着色取决于编辑器与语言。Orca 主题接口只接受纯色 token，不支持渐变；Aurora 用相邻色阶与明度差表达层次，未注入 CSS。可用 `orca plugin validate .` 验证配置；Windows 上可用 Python 与 Pillow 运行 `python tools/build_specimen.py` 重建样张与色表。
