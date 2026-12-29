# XCPC Tracker · 题单打卡

用 Markdown 管理算法训练进度的本地桌面工具。可以在窗口里勾选，也可以在 Typora 里直接改题单。无需注册，启动时不联网。

[下载 ZIP](https://github.com/Corrfun/xcpc-tracker/archive/refs/heads/main.zip) · [浏览示例题单](examples)

## 运行

需要 Python 3.10 或更新版本及 Tkinter，只用标准库。主要在 Windows 上测试。

1. 下载 ZIP 并解压到可写目录。
2. 双击 `题单打卡.pyw`。如果没有关联 Python，在解压目录打开终端运行 `python 题单打卡.pyw`。
3. 首次启动会将 `examples/` 中的 5 份示例题单和难度、题解数据复制到 `data/`，已存在的同名文件不会被覆盖。

示例收录 30 道 Codeforces 和 AtCoder 题目，涵盖数据结构、字符串、数学、动态规划和图论。打开题面、比赛或题解需要联网。

## 用法

| 操作 | 效果 |
| --- | --- |
| 点击完成列或按空格 | 切换完成状态。同一链接跨题单同步 |
| 点击 ☆ | 加入复做列表，已通过的题也可以再抽 |
| 双击题名或按 Enter | 打开题面 |
| Ctrl+F | 搜索题号、标题、分组或训练点，多个关键词用空格分隔 |
| 盲练 | 隐藏训练点、难度和分组，按链接去重并打乱顺序 |
| 随机抽题 | 在当前筛选结果中抽取，默认抽未完成题目 |
| Ctrl 加号键位 / Ctrl 减号 | 调整表格字号 |

难度为随包快照，CF 使用 [Codeforces rating](https://codeforces.com/)，AT 使用 [AtCoder Problems](https://kenkoooo.com/atcoder/) 的非官方估值。两个平台分别分档。题解可能是整场比赛的讲解。

## 换成自己的题单

编辑 `data/` 下对应的 `*题单.md`，保留五个文件名和表格格式。保存后在窗口中点刷新。不要同时从编辑器和程序写入同一文件。

```markdown
## 01 示例分组

| 完成 | 题目 | 训练点 |
| :---: | --- | --- |
| ☐ | [ABC330E Mex and Update](https://atcoder.jp/contests/abc330/tasks/abc330_e) | 维护缺失集合 |
```

- 使用 UTF-8 编码。每题一行，状态写 `☐` 或 `☑`。分隔符两侧各留一个空格，题名和训练点中避免竖线。
- 支持 HTTPS 链接。想用本地题面时，在 `data/` 同级建 `Contest/`，链接写成 `../Contest/sample.pdf#page=2`，再用「本地真题」筛选。仓库不附比赛 PDF。
- `data/难度.json` 按题面链接记录 `["CF", 1800, 3]` 或 `["AT", 1100, 2]`。档位 1 至 4 分别对应巩固、主练、进阶、挑战。未登记也能打卡。`data/外站题解.json` 可以登记 AtCoder 官方 editorial 或 Codeforces 博客链接。

## 备份与更新

打卡直接写入 `data/` 里的 Markdown，星标写入 `data/复做.json`。备份或换电脑时复制整个 `data/`。升级时保留该目录。Git 默认忽略 `data/` 和 `Contest/`，请单独备份。

运行 `python -m tkinter` 可检查本机是否具备图形环境。无法双击启动时，用终端执行脚本可查看报错。
