# 第二部分：视觉

本部分介绍面向视觉无障碍的辅助技术。

操作系统提供两种主要的用户交互界面：虚拟终端与各类桌面环境。

虚拟终端通常记为 [vt(4)](https://man.freebsd.org/cgi/man.cgi?query=vt&sektion=4&format=html)，它是系统内置的[虚拟控制台](https://docs.freebsd.org/en/books/handbook/basics/#consoles)。虚拟终端默认安装，提供命令行界面，并在启动时自动运行。其与视觉无障碍相关的功能详见[虚拟终端](../di-2-zhang-xu-ni-zhong-duan/2.1.-jian-jie.md)一章。

桌面环境提供窗口、菜单、按钮等图形元素。你可以通过 [Ports 与软件包](https://docs.freebsd.org/en/books/handbook/ports/) 安装它们；请参阅 FreeBSD 手册中的 [X Window 系统](https://docs.freebsd.org/en/books/handbook/x11/)、[Wayland](https://docs.freebsd.org/en/books/handbook/wayland/) 与[桌面环境](https://docs.freebsd.org/en/books/handbook/desktop/) 各章。本部分说明如何安装、配置并使用配色方案、主题以及视觉无障碍功能，这些内容旨在帮助图形环境中的低视力用户与失明用户。
