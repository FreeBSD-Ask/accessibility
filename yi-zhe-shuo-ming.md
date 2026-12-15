# 译者说明

本书译自 FreeBSD 官方文档仓库 `freebsd-doc` 中的无障碍手册（`documentation/content/en/books/accessibility/`），翻译基准版本为 `4433d7f8692a110a2b4c2e8647abb116d60840a2`（2026-10-28）。该书在 `docs.freebsd.org` 上的 HTML 版本滞后于 AsciiDoc 源，遇有差异一律以 AsciiDoc 源为准。

本书面向中文读者，第二人称统一使用“你”。界面元素名称按中文习惯译出并以**加粗**标示；产品名、软件包名、命令、选项、配置文件键名以及手册页名称一律保留原文。

## 术语对照表

下表为全书统一译名。新增或修改术语时须同时更新本表，不得只改正文。

| 英文 | 中文 | 备注 |
| ---- | ---- | ---- |
| accessibility | 无障碍 | 不译为“可访问性”；作性质解时可用“无障碍性”，如“可读性与无障碍性” |
| assistive technology | 辅助技术 | |
| AT-SPI | AT-SPI | 首次出现时给出全称与中文解释 |
| blindness | 失明 | 指全盲；泛指视力障碍时用“视力障碍” |
| low vision | 低视力 | |
| color blindness | 色盲 | |
| color blindness correction | 色盲校正 | KDE 模块项名称 |
| screen reader | 屏幕阅读器 | |
| screen magnifier | 屏幕放大镜 | |
| magnifier lens | 放大镜镜头 | 表格列名用“自动移动镜头” |
| Braille | 盲文 | |
| Braille display | 盲文显示器 | |
| speech synthesizer | 语音合成器 | |
| speech synthesis | 语音合成 | |
| Text-To-Speech | 文本转语音 | 首次出现时括注英文全称 |
| virtual terminal | 虚拟终端 | |
| virtual console | 虚拟控制台 | |
| command-line interface | 命令行界面 | |
| Text User Interface | 文本用户界面 | 缩写 TUI 可直接使用 |
| desktop environment | 桌面环境 | |
| graphical environment | 图形环境 | |
| color scheme | 配色方案 | |
| theme | 主题 | |
| icon theme | 图标主题 | |
| high contrast | 高对比度 | |
| color temperature | 色温 | |
| gamma | 伽马 | |
| brightness | 亮度 | |
| backlight | 背光 | |
| resolution | 分辨率 | |
| display mode | 显示模式 | |
| foreground | 前景 | |
| background | 背景 | |
| palette | 调色板 | |
| desktop size | 桌面尺寸 | |
| scaling | 缩放 | HiDPI scaling 译为“HiDPI 缩放” |
| font | 字体 | |
| monospace font | 等宽字体 | |
| anti-aliasing | 抗锯齿 | |
| hinting | 微调（Hinting） | 首次出现时括注英文 |
| sub-pixel rendering | 次像素渲染 | |
| sub-pixel order | 次像素顺序 | |
| mouse cursor | 鼠标光标 | |
| mouse pointer | 鼠标指针 | |
| pointer location | 指针位置 | |
| mailing list | 邮件列表 | |
| IRC | IRC | 首次出现时括注 Internet Relay Chat |
| daemon | 守护进程 | |
| kernel module | 内核模块 | |
| environment variable | 环境变量 | |
| configuration options | 配置选项 | |
| priority | 优先级 | |
| boot | 启动 | |
| reboot | 重启 | |
| shutdown | 关机 | |
| drop-down menu | 下拉菜单 | |
| checkbox | 复选框 | |
| dialog | 对话框 | |
| keyboard shortcut | 快捷键 | |
| navigation pane | 导航窗格 | |
| translation table | 转换表 | 指 Liblouis 的盲文转换表 |
| Grade 2 | Grade 2 | 指英语二级盲文，保留原文 |
| living document | 动态文档 | |
| ongoing effort | 持续推进的工作 | |

## 保留原文不译的词语

| 词语 | 说明 |
| ---- | ---- |
| Ports | 指 FreeBSD 的 Ports 集合体系，首字母大写，不译为“端口” |
| port | 指具体的软件移植条目，小写保留，不译为“端口” |
| package | 译为“软件包”；`pkg` 命令保留原文 |
| root | 保留原文，写作“root 用户”时不加行间代码 |
| shell | 保留原文，不译为“壳”或“外壳” |
| repository | 指软件包存储库时译为“存储库”，指代码托管仓库时译为“仓库” |

## 排版与转换约定

- 路径（含 `/` 的字符串，如 **/etc/rc.conf**、**/usr/share/vt/fonts/**）与 IP 地址一律加粗，不用行间代码包裹。
- 命令、选项、参数、配置项、文件名匹配模式使用行间代码，例如 `sysctl kern.vt.enable_bell=1`；单独出现的裸命令（如 mv、cp）不加行间代码。
- 正文引号使用中文全角双引号 “”，不使用英文直引号，也不使用直角引号。
- 代码块内只翻译注释，命令、配置项、输出内容一律照录。AsciiDoc 的行内标注（`<1>`、`<.>`）在 Markdown 中转换为代码块下方的有序说明列表，不保留标记本身。
- 提示类内容使用引用块并以 **注意**、**提示**、**警告** 起始；提示中含多行命令时，改用加粗引导句加正文，避免在引用块内嵌代码块。
- 源文缺陷（命令笔误、拼写错误、重复句、路径粘连等）不静默改写：命令与配置照录，另起 **译注** 说明；纯排版问题在 [编辑日志](CHANGELOG.md) 的勘误小节登记。
- 文献条目（如开发章引用的论文）保留原文题名与作者格式，仅翻译“可访问于”“载于”等说明性成分。
- 书籍内部交叉引用使用相对路径链接到对应小节文件；指向 FreeBSD 手册的链接一律使用 `docs.freebsd.org` 的官方英文路径，避免中文手册改版后产生死链。
- 章节标题编号与英文原版 1:1 对应，编号格式为 `1.1.标题`，编号与标题之间不留空格，与 FreeBSD 中文手册项目保持一致。
