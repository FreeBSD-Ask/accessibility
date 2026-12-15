# FreeBSD 无障碍手册

面向 FreeBSD 用户与开发者，介绍操作系统中可用的辅助技术。

[![翻译进度](https://img.shields.io/badge/翻译进度-三审三校完成-brightgreen)](CHANGELOG.md)

本书是 FreeBSD 官方《Accessibility Handbook》的中文翻译。翻译基准为 `freebsd-doc` 仓库中 `documentation/content/en/books/accessibility/` 的 AsciiDoc 源，commit `4433d7f8692a110a2b4c2e8647abb116d60840a2`（2026-10-28）；英文原版见 <https://docs.freebsd.org/en/books/accessibility/book/>。

## 项目状态

- ✅ 摘要与前言共 4 节翻译完成
- ✅ 第 1 至第 6 章共 32 节翻译完成
- ✅ 全部内容完成三审三校（逐句全量，2026-12-15）

目前持续跟进英文原版的更新，并按 [编辑日志](CHANGELOG.md) 的勘误清单核验源文缺陷。

## 内容概要

| 部分 | 章节 | 内容 |
| ---- | ---- | ---- |
| 第一部分 通用 | 第 1 章 求助 | 邮件列表、IRC、Ports 与软件包的求助途径 |
| 第二部分 视觉 | 第 2 章 虚拟终端 | 虚拟控制台的颜色、分辨率、字体与响铃 |
| 第二部分 视觉 | 第 3 章 高对比度 | 高对比度主题与图标、色温、亮度、色盲校正 |
| 第二部分 视觉 | 第 4 章 低视力 | 桌面缩放、易读字体、屏幕放大镜、鼠标光标 |
| 第二部分 视觉 | 第 5 章 失明 | 屏幕阅读器、语音合成器、文本编辑器、盲文转换 |
| 第二部分 视觉 | 第 6 章 开发 | 颜色、命令行界面、辅助技术库与检查工具 |

原书第二部分刻意不含图片，以最大限度保证无障碍性；本仓库同样不含图片资源。

## 目录结构

```sh
accessibility/
├── SUMMARY.md          # 全书目录结构（GitBook 数据源）
├── CHANGELOG.md        # 编辑日志与源文勘误
├── yi-zhe-shuo-ming.md # 译者说明与术语对照表
├── AGENTS.md           # 协作约定
├── zhai-yao.md         # 摘要
├── qian-yan/           # 前言
├── di-1-zhang-qiu-zhu/     # 第 1 章 求助
├── di-2-zhang-xu-ni-zhong-duan/ # 第 2 章 虚拟终端
├── di-3-zhang-gao-dui-bi-du/    # 第 3 章 高对比度
├── di-4-zhang-di-shi-li/        # 第 4 章 低视力
├── di-5-zhang-shi-ming/         # 第 5 章 失明
├── di-6-zhang-kai-fa/           # 第 6 章 开发
├── en/                 # 英文 AsciiDoc 原版归档
└── script/             # 维护脚本
```

## 贡献指南

欢迎通过 PR 贡献力量。提交前请先阅读 [AGENTS.md](AGENTS.md) 与 [译者说明](yi-zhe-shuo-ming.md)。

### 翻译规范

1. **术语一致性**：以 [译者说明](yi-zhe-shuo-ming.md) 的对照表为准，新增术语先登记再使用。
2. **CJK 空格**：中英文、中文与数字之间必须加半角空格。
3. **命令行前缀**：`%` 表示普通用户，`#` 表示 root，沿用原书约定。
4. **禁止 HTML**：本项目不支持任何 HTML 语法。
5. **文件命名**：使用拼音 slug，不得包含空格、中文字符或英文冒号。
6. **源文缺陷**：不静默改写命令与配置，另加译注或在 [编辑日志](CHANGELOG.md) 登记。

### 标题管理

章节标题必须通过 `SUMMARY.md` 修改。直接编辑 `.md` 文件的 `# 标题` 会被 CI 覆盖。

### 提交流程

1. Fork 本仓库。
2. 创建分支：`git checkout -b fix/chapter-X-translation`。
3. 提交修改：`git commit -m "fix: 修正第 X 章翻译错误"`。
4. 推送分支：`git push origin fix/chapter-X-translation`。
5. 创建 Pull Request，在描述中列出每处修改及原因。

### 校对工作流程

1. 打开 [英文原版](https://docs.freebsd.org/en/books/accessibility/book/) 或 `en/` 中的 AsciiDoc 源对照阅读。
2. 逐句检查，重点关注事实性错误、漏译、表达生硬与版本过时。
3. 修改后提交 PR，说明中给出修改依据。

## 相关链接

- 英文原址：<https://docs.freebsd.org/en/books/accessibility/book/>
- 上游文档源：<https://github.com/freebsd/freebsd-doc>
- 编辑日志：[CHANGELOG.md](CHANGELOG.md)
- 术语对照：[yi-zhe-shuo-ming.md](yi-zhe-shuo-ming.md)

## 许可证

```text
Copyright 2025 The FreeBSD Foundation.

Redistribution and use in source (AsciiDoc) and 'compiled' forms (HTML, PDF,
EPUB and so forth) with or without modification, are permitted provided that
the following conditions are met:

1. Redistributions of source code (AsciiDoc) must retain the above copyright
   notice, this list of conditions and the following disclaimer as the first
   lines of this file unmodified.

2. Redistributions in compiled form (converted to PDF, EPUB and other formats)
   must reproduce the above copyright notice, this list of conditions and the
   following disclaimer in the documentation and/or other materials provided
   with the distribution.

THIS DOCUMENTATION IS PROVIDED BY THE FREEBSD DOCUMENTATION PROJECT "AS IS" AND
ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE FREEBSD DOCUMENTATION PROJECT BE LIABLE FOR
ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
(INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON
ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
DOCUMENTATION, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```

译文部分遵循 [BSD 2-Clause 许可证](LICENSE)，原文版权归 FreeBSD 基金会所有，详见 [COPYRIGHT](COPYRIGHT)。

## 致谢

感谢原书作者 Alfonso S. Siciliano，以及所有参与翻译与校对的社区成员。
