# XCPC Tracker · 题单打卡

用 Markdown 管理算法训练进度的本地桌面工具。可以在窗口里勾选，也可以在 Typora 里直接改题单。无需注册，启动时不联网。

[下载 ZIP](https://github.com/Corrfun/xcpc-tracker/archive/refs/heads/main.zip) · [浏览完整题单](examples)

![XCPC Tracker 浅色界面](docs/desktop.png)

[查看深色界面](docs/dark.png)

## 运行

需要 Python 3.10 或更新版本及 Tkinter，只用标准库。新版界面使用 HTML、CSS 和 JavaScript，无需安装 Node.js。主要在 Windows 上测试。

1. 下载 ZIP 并解压到可写目录。
2. 双击 `题单打卡.pyw`。如果没有关联 Python，在解压目录打开终端运行 `python 题单打卡.pyw`。
3. 首次启动会将 `examples/` 中的 8 份专项题单和难度、题解数据复制到 `data/`，已存在的同名文件不会被覆盖。

Windows 优先通过 Edge 或 Chrome 打开独立窗口，其他环境使用默认浏览器。本地服务只监听 `127.0.0.1`，最后一次心跳约 4 分钟后退出。窗口长期休眠导致连接失效时，重新双击启动即可。原 Tk 界面保留在 `经典版.pyw`，两版共用同一份进度。

## 专项题单

八个模块共 948 条训练记录，按链接去重后为 **910 道题**。同一道题可在不同模块练不同的思路。每节先简述方法，再列出题目和训练点。

| 题单 | 条目数 |
| --- | ---: |
| [数据结构](examples/数据结构题单.md) | 241 |
| [字符串](examples/字符串题单.md) | 144 |
| [数学](examples/数学题单.md) | 123 |
| [动态规划](examples/动态规划题单.md) | 133 |
| [图论](examples/图论题单.md) | 139 |
| [计算几何](examples/计算几何题单.md) | 48 |
| [博弈论](examples/博弈论题单.md) | 41 |
| [Ad Hoc](examples/AdHoc题单.md) | 79 |

Ad Hoc 包含贪心、思维、构造、交互和通信。选中该专题后搜索「交互题」或「通信题」即可单练。升级时保留 `data/`，重新启动程序会补上缺少的题单，并按链接继承已有进度。

打开题面、比赛或题解需要联网。部分区域赛链接进入 QOJ 赛场，需要登录后按题号选题。比赛链接末尾的 `#problem-A` 等标记用于区分同一比赛的不同题目。仓库只收录题目链接和训练笔记，不包含赛卷或题解原文。

## 用法

| 操作 | 效果 |
| --- | --- |
| 点击完成列或按空格 | 切换完成状态。同一链接跨题单同步 |
| 点击 ☆ | 加入复做列表，已通过的题也可以再抽 |
| 单击题目 | 查看训练点、比赛入口与题解，支持深浅色切换 |
| 双击题名或按 Enter | 打开题面 |
| Ctrl+F | 搜索题号、标题、分组或训练点，多个关键词用空格分隔 |
| 盲练 | 隐藏训练点、难度和分组，按链接去重并打乱顺序 |
| 随机抽题 | 在当前筛选结果中抽取，默认抽未完成题目 |
| Ctrl 加号键位 / Ctrl 减号 | 调整表格字号 |

可按平台和难度筛选。「赛场真题」按比赛链接、本地路径或题名中的 ICPC、CCPC、UCup 标识筛选。难度为随包快照，CF 使用 [Codeforces rating](https://codeforces.com/)，AT 使用 [AtCoder Problems](https://kenkoooo.com/atcoder/) 的非官方估值。两个平台分别分档。

洛谷题直接显示[洛谷难度](https://help.luogu.com.cn/manual/luogu/problem/difficulty)，来自 [2026-12-28 开放题库快照](https://cdn.luogu.com.cn/problemset-open/latest.ndjson.gz) 的 `difficulty` 字段，仅收录本题单对应的 172 个难度值。可在难度菜单中按原始等级选择。跨平台筛选时将 1～3、4～5、6、7～8 分别归入巩固、主练、进阶、挑战，四档划分仅供本工具选题。题解可能是整场比赛的讲解。

## 换成自己的题单

编辑 `data/` 下对应的 `*题单.md`，保留八个文件名和表格格式。保存后在窗口中点刷新。不要同时从编辑器和程序写入同一文件。

```markdown
## 01 示例分组

| 完成 | 题目 | 训练点 |
| :---: | --- | --- |
| ☐ | [ABC330E Mex and Update](https://atcoder.jp/contests/abc330/tasks/abc330_e) | 维护缺失集合 |
```

- 使用 UTF-8 编码。每题一行，状态写 `☐` 或 `☑`。分隔符两侧各留一个空格，题名和训练点中避免竖线。
- 支持 HTTPS 链接。想用本地题面时，在 `data/` 同级建 `Contest/`，链接写成 `../Contest/sample.pdf#page=2`，再用「赛场真题」筛选。仓库不附比赛 PDF。
- `data/难度.json` 按题面链接记录 `["CF", 1800, 3]` 或 `["AT", 1100, 2]` 或 `["LG", 4, 2]`。档位 1 至 4 分别对应巩固、主练、进阶、挑战。未登记也能打卡。`data/外站题解.json` 可以登记 AtCoder 官方 editorial 或 Codeforces 博客链接。

## 备份与更新

打卡直接写入 `data/` 里的 Markdown，星标写入 `data/复做.json`。备份或换电脑时复制整个 `data/`。升级时保留该目录。若之前下载了 30 题示例版，先关闭程序，将原 `data/` 改名备份，重启生成完整题单，再按题目链接迁移原进度。Git 默认忽略 `data/` 和 `Contest/`，请单独备份。

运行 `python -m tkinter` 可检查本机是否具备图形环境。无法双击启动时，用终端执行脚本可查看报错。
