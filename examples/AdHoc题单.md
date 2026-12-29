# Ad Hoc 专项题单

01～04 贪心，05～06 思维，07～08 构造，09 交互，10 通信，11 归纳构造。交互与通信请按原平台协议提交，部分 QOJ 链接需进比赛后选题。双程序通信题在本地运行时还需要配套的交互器。

## 01 交换顺序

想清楚相邻两项颠倒以后，后面的代价是否会变。若后缀不受影响，就只比较这两项。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [ABC131D Megalomania](https://atcoder.jp/contests/abc131/tasks/abc131_d) | 按截止时间排序，找第一个来不及的前缀 |
| ☐ | [CF545C Woodcutters](https://codeforces.com/problemset/problem/545/C) | 从左往右伐树，同样能砍时尽量给右边留空间 |
| ☐ | [CF1157E Minimum Array](https://codeforces.com/problemset/problem/1157/E) | 固定第一处不同的位置，优先消耗能让当前位取到最小值的数 |
| ☐ | [CF922D Robot Vacuum Cleaner](https://codeforces.com/problemset/problem/922/D) | 拼接两串时，只有跨串的 sh 数量发生变化 |
| ☐ | [ABC268F Best Concatenation](https://atcoder.jp/contests/abc268/tasks/abc268_f) | 对比两串交换前后，X 的数量和数字和分别扮演什么角色 |
| ☐ | [2023 ICPC 南京 L · Elevator](https://qoj.ac/contest/1435#problem-L) | 按楼层从高到低装电梯，用每个高度至少要经过几趟证明下界 |
| ☐ | [2023 ICPC 南京 G · Knapsack](https://qoj.ac/contest/1435#problem-G) | 交换免费选和付费选的物品，找出两类物品按重量排序后的分界 |

## 02 允许反悔的贪心

每次先接受新选择，第一次违反约束时，再从已经选过的东西里找一项撤销。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [CF1374E1 Reading Books (easy version)](https://codeforces.com/problemset/problem/1374/E1) | 分开存两人都喜欢和只有一人喜欢的书，枚举共用名额 |
| ☐ | [CF1526C2 Potions (Hard Version)](https://codeforces.com/problemset/problem/1526/C2) | 生命值变负时，从喝过的药里退掉哪一瓶 |
| ☐ | [CF1249D2 Too Many Segments (hard version)](https://codeforces.com/problemset/problem/1249/D2) | 扫到覆盖次数超限时，删除右端点最远的区间 |
| ☐ | [ABC325D Printing Machine](https://atcoder.jp/contests/abc325/tasks/abc325_d) | 同时可用的物品先处理最早过期的，空闲时跳到下个事件 |
| ☐ | [CF865D Buy Low Sell High](https://codeforces.com/problemset/problem/865/D) | 把今天卖出的机会重新放回堆，允许以后改成更高的卖价 |
| ☐ | [ABC249F Ignore Operations](https://atcoder.jp/contests/abc249/tasks/abc249_f) | 倒序枚举最后一次赋值，动态调整能跳过的负加数 |
| ☐ | [CF1374E2 Reading Books (hard version)](https://codeforces.com/problemset/problem/1374/E2) | 书必须恰好选满，移动共用名额时维护剩余候选中最便宜的若干本 |

## 03 从两端确定答案

### 固定边界

一旦选好了两端，还能不能把中间的元素都选上？先看最坏的限制会在哪几个位置取到。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [2026 ICPC 陕西邀请赛 J · Would You Make a Convex?](https://qoj.ac/contest/3766#problem-J) | 任取三根都要合法，只需检查最短两根与最长一根，排序后找最长可行段 |
| ☐ | [CF1256C Platforms Jumping](https://codeforces.com/problemset/problem/1256/C) | 平台间最多空多少格，剩余平台总长又限制了什么 |
| ☐ | [2026 CCPC 荆州 I · In a Single Sort](https://qoj.ac/contest/5584#problem-I) | 选 k 个位置排序最多能把几个 1 换成 0，额外名额怎么补 |
| ☐ | [CF1530E Minimax](https://codeforces.com/problemset/problem/1530/E) | 先检查是否有只出现一次的字符，再考虑怎样隔开最小字符 |

### 确定搭档再缩小范围

先尝试固定最难配对的元素，再检查剩下的选择能否由两端贪心确定。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [CF1474C Array Destruction](https://codeforces.com/problemset/problem/1474/C) | 固定最大数的搭档后，每轮剩余最大数能和谁配对 |
| ☐ | [CF1508A Binary Literature](https://codeforces.com/problemset/problem/1508/A) | 从三个串中挑出两个，让同一个字符充当合并时的定位点 |
| ☐ | [2024 ICPC 南京 K · Strips](https://qoj.ac/contest/1828#problem-K) | 黑格切段，先求最少纸条数，再从右往左修正越界位置 |

## 04 把最优值改成判定

假设答案已经给出，重新描述每个元素能带来的贡献。特别留意严格过半和恰好一半的区别。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [CF1201C Maximum Median](https://codeforces.com/problemset/problem/1201/C) | 抬高中位数时，算出至少要给哪些位置补差 |
| ☐ | [CF1486D Max Median](https://codeforces.com/problemset/problem/1486/D) | 中位数下界化成正负一，长度下限对应可选前缀范围 |
| ☐ | [2023 CCPC 桂林 M · Flipping Cards](https://qoj.ac/contest/1404#problem-M) | 固定中位数门槛，把每张牌翻面前后的达标差看作区间收益 |
| ☐ | [ABC063D Widespread](https://atcoder.jp/contests/abc063/tasks/arc075_b) | 扣掉每轮全体受到的伤害，再算单独攻击的总次数 |
| ☐ | [CF1610C Keshi Is Throwing a Party](https://codeforces.com/problemset/problem/1610/C) | 从小到大选人，已选人数和目标人数一起决定当前人能否加入 |
| ☐ | [CF1843E Tracking Segments](https://codeforces.com/problemset/problem/1843/E) | 二分操作次数，每个区间只检查被点亮的位置是否过半 |
| ☐ | [2026 ICPC 成都 K · Keep Your Distance](https://qoj.ac/contest/4607#problem-K) | 下一步只要求离得足够远，前一层的可行坐标需要保留哪些极值 |

## 05 从结果倒推操作

最后一次操作会留下什么痕迹？撤掉它以后，把已经无法观察到的部分当成任意值。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [CF1207B Square Filling](https://codeforces.com/problemset/problem/1207/B) | 枚举全为 1 的小方块，用覆盖结果反验原图 |
| ☐ | [ABC216D Pair of Balls](https://atcoder.jp/contests/abc216/tasks/abc216_d) | 从暴露的颜色配对开始删除，检查是否会卡在环上 |
| ☐ | [CF1481C Fence Painting](https://codeforces.com/problemset/problem/1481/C) | 从最后一次刷漆开始，给前面多余的油漆找可覆盖的位置 |
| ☐ | [CF1618F Reverse](https://codeforces.com/problemset/problem/1618/F) | 从目标二进制串反推，判断翻转及末尾补位能留下哪些核心片段 |
| ☐ | [CF1644D Cross Coloring](https://codeforces.com/problemset/problem/1644/D) | 倒序看每次染色，判断是否至少留下一个可见格子 |
| ☐ | [CF1638D Big Brush](https://codeforces.com/problemset/problem/1638/D) | 倒着擦除同色方块，只重新检查与它相交的方块 |

## 06 操作不变量

把一次操作拆到单个位置上，先找永远改不掉的量，再证明剩下的差距都能消掉。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [2025 ICPC 南京 C · Distributing Candies](https://qoj.ac/contest/2581#problem-C) | 小于 n 的正因子有多大，两项之和要达到 n 时还有多少选择 |
| ☐ | [CF1631B Fun with Even Subarrays](https://codeforces.com/problemset/problem/1631/B) | 从末尾相等段出发，一次操作最多把覆盖范围扩大多少 |
| ☐ | [CF1627C Not Assigning](https://codeforces.com/problemset/problem/1627/C) | 从度数为三的点推出矛盾，在路径上交替赋质数 |
| ☐ | [CF1559C Mocha and Hiking](https://codeforces.com/problemset/problem/1559/C) | 找到能把额外顶点插入有向链的位置，单独处理首尾 |
| ☐ | [CF1365F Swaps Again](https://codeforces.com/problemset/problem/1365/F) | 对称位置总是一起移动，区分整对置换和对内翻转 |
| ☐ | [CF1983D Swap Dilemma](https://codeforces.com/problemset/problem/1983/D) | 两个排列同步交换，比较置换奇偶性 |
| ☐ | [CF1630A And Matching](https://codeforces.com/problemset/problem/1630/A) | 利用互补数配对清空按位与，只改少数几对补出目标 |

## 07 构造达到下界的方案

先写出无论怎么做都绕不开的代价，然后让每一步尽量同时满足多个限制。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [CF1325D Ehab the Xorcist](https://codeforces.com/problemset/problem/1325/D) | 按异或与总和的差分类，依次判断零个到三个数能否实现 |
| ☐ | [CF1515C Phoenix and Towers](https://codeforces.com/problemset/problem/1515/C) | 每次放到当前最矮的塔，用最后放上的积木约束高度差 |
| ☐ | [CF1497C2 k-LCM (hard version)](https://codeforces.com/problemset/problem/1497/C2) | 先拆出若干个 1，把剩余问题压到三个数 |
| ☐ | [CF1515D Phoenix and Socks](https://codeforces.com/problemset/problem/1515/D) | 先消去左右同色对，再看一次换边最多能省几次染色 |
| ☐ | [CF1854A1 Dual (Easy Version)](https://codeforces.com/problemset/problem/1854/A1) | 先统一符号，再决定从哪一端做累加 |
| ☐ | [CF1854A2 Dual (Hard Version)](https://codeforces.com/problemset/problem/1854/A2) | 分别核算两种统一符号方案的操作数，卡住更紧的上限 |
| ☐ | [2025 ICPC 成都 A · A Lot of Paintings](https://qoj.ac/contest/2567#problem-A) | 把四舍五入反推成半开区间，选公共分母后分配剩余量 |
| ☐ | [2025 CCPC 济南 K · Card Game](https://qoj.ac/contest/2693#problem-K) | 找第一张牌不可避免的失分，再安排后手出牌达到下界 |

## 08 局部拼接构造

先画最小可重复的块。拼接时只检查跨块边界，剩余的几行几列单独处理。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [CF1512B Almost Rectangle](https://codeforces.com/problemset/problem/1512/B) | 两个标记同行或同列时，补出另一条边 |
| ☐ | [CF1520C Not Adjacent Matrix](https://codeforces.com/problemset/problem/1520/C) | 用奇偶分组隔开连续整数，检查两段交界 |
| ☐ | [2024 ICPC 昆明 M · Matrix Construction](https://qoj.ac/contest/1871#problem-M) | 沿副对角线编号，检查横边和竖边的端点和如何交错 |
| ☐ | [ABC092D Grid Components](https://atcoder.jp/contests/abc092/tasks/arc093_b) | 上下两片背景中各挖互不相邻的孤岛 |
| ☐ | [CF989C A Mist of Florescence](https://codeforces.com/problemset/problem/989/C) | 四块底色循环借位，每种颜色保留一个主体 |
| ☐ | [2026 ICPC 沈阳 H · Perfect Puzzle](https://qoj.ac/contest/4926#problem-H) | 让一部分颜色的落点被强制确定，再检查剩余区域的凸性和唯一性 |
| ☐ | [ABC326D ABC Puzzle](https://atcoder.jp/contests/abc326/tasks/abc326_d) | 先枚举满足行首约束的行，再按列首和重复字符剪枝 |
| ☐ | [2025 ICPC 武汉 C · Not Aqre](https://qoj.ac/contest/2609#problem-C) | 小宽度单独构造，检查重复块拼接后每种颜色仍然八连通 |

## 09 交互题

### 二分与定位

每次回答能排除哪些候选？按最坏分支算次数，比较结果有相等时别漏掉第三个分支。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [ABC299D Find by Query](https://atcoder.jp/contests/abc299/tasks/abc299_d) | 最多 20 问，只维护两端字符不同，串本身不保证单调 |
| ☐ | [ABC269E Last Rook](https://atcoder.jp/contests/abc269/tasks/abc269_e) | 最多 20 问，用矩形里的车数分别找空行和空列 |
| ☐ | [CF1486C2 Guessing the Greatest (hard version)](https://codeforces.com/problemset/problem/1486/C2) | 最多 20 问，先用次大值的位置确定最大值在哪一侧 |
| ☐ | [CF1697D Guess The String](https://codeforces.com/problemset/problem/1697/D) | 单点最多 26 问、区间最多 6000 问，按字符最后出现位置二分 |
| ☐ | [CF1934C Find a Mine](https://codeforces.com/problemset/problem/1934/C) | 至多 4 问，先利用角点到地雷的曼哈顿距离，再验证候选交点 |
| ☐ | [2024 ICPC 南京 G · Binary Tree](https://qoj.ac/contest/1828#problem-G) | 至多 ⌊log₂ n⌋ 问，比距离时要让相等分支也不超过一半 |
| ☐ | [2024 ICPC 杭州 I · Identify Chord](https://qoj.ac/contest/1893#problem-I) | 最多 40 问，先找一段被弦缩短的路径，再定位两个端点 |

### 还原隐藏信息

先决定最终需要区分多少种情况。能批量询问时，让不同候选产生不同的回答序列。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [CF1167B Lost Numbers](https://codeforces.com/problemset/problem/1167/B) | 最多 4 问，枚举排列并用已知乘积排除候选 |
| ☐ | [ABC337E Bad Juice](https://atcoder.jp/contests/abc337/tasks/abc337_e) | 一次提交全部分组，用最少的二进制回答区分 N 个位置 |
| ☐ | [CF1556D Take a Guess](https://codeforces.com/problemset/problem/1556/D) | 最多 2n 问，用 AND 与 OR 求两数和，前三个位置联立 |
| ☐ | [ABC313D Odd or Even](https://atcoder.jp/contests/abc313/tasks/abc313_d) | 最多 N 问，每次恰选奇数 K 个位置，先求相对关系再定绝对值 |
| ☐ | [CF1665D GCD Guess](https://codeforces.com/problemset/problem/1665/D) | 30 问，从低位向上构造两个偏移量，让 gcd 暴露下一位 |
| ☐ | [2026 ICPC 成都 H · Hidden Order](https://qoj.ac/contest/4607#problem-H) | 至多 2n−3 问，严格大于返回否时还可能相等，按自适应回答验算 |
| ☐ | [2025 ICPC 武汉 H · Restore the Array](https://qoj.ac/contest/2609#problem-H) | 至多 2n−2 问，把最大异或返回值还原成叶子，安排未知分支的探索顺序 |

### 图上移动与询问预算

区分实际走过的边和发出的询问。要求最少次数时，尝试把每次提问当作一条可用边。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [ABC305F Dungeon Explore](https://atcoder.jp/contests/abc305/tasks/abc305_f) | 最多移动 2N 次，把回溯也计入预算，到达终点立即停止 |
| ☐ | [CF1534D Lost Tree](https://codeforces.com/problemset/problem/1534/D) | 至多 ⌈n/2⌉ 问，选奇层或偶层补齐边，记得根已经问过 |
| ☐ | [ABC355E Guess the Sum](https://atcoder.jp/contests/abc355/tasks/abc355_e) | 必须达到最少询问次数，把合法区间当成前缀下标之间的边 |
| ☐ | [2024 ICPC 沈阳 G · Guess the Polygon](https://qoj.ac/contest/1865#problem-G) | 最多 n−2 问，利用相邻横坐标间截长的线性变化求面积 |

## 10 通信题

分别写出发送方和接收方的输入。先想接收方怎样唯一解码，再反推编码，尤其要检查重排、映射以后还看得见什么。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [2026 CCPC 长春 I · 事不过三](https://qoj.ac/contest/4582/problem/22918) | 发送 n 位串，接收端只见长度不超过 ⌊3n/2⌋ 的无三连串，检查分块交界 |
| ☐ | [2026 辽宁省赛 M · 猫猫虫想吃麦香鱼 2](https://qoj.ac/contest/4707/problem/25517) | 编码三层以内的树，至多传 n−1 个不超过 n−1 的数，利用已知 BFS 顺序 |
| ☐ | [2026 ICPC 成都 I · Invisible Edges](https://qoj.ac/contest/4607#problem-I) | 森林每点只留一个 1 到 2n 的标号，重编号后如何从标号恢复父子关系 |
| ☐ | [2026 ICPC 深圳邀请赛 H · Telepathy](https://qoj.ac/contest/3588#problem-H) | 只能往小集合里加一个数，接收方从打乱后的集合中认出新增元素 |
| ☐ | [UCup 4-13 Ōokayama K · Two-Way Communication](https://qoj.ac/contest/2921#problem-K) | 两人各有一个 64 位数，合计最多发送 76 位，双方都要知道较小值 |
| ☐ | [2025 ICPC 沈阳 C · Buggy Painting Software II](https://qoj.ac/contest/2641#problem-C) | 用每种符号各三次的 3m 长序列传一个数，接收方只见任意非平凡二划分后的结果 |
| ☐ | [2026 ICPC 西安 K · Kikai No Tsubasa](https://qoj.ac/contest/4593#problem-K) | 已知一组合法排列，最多传 500000 位，对方只需构造任意一组合法解 |

## 11 归纳构造

### 先放一对再缩小规模

先试着让两个位置配对。删掉它们以后，剩下的限制能否改写成同一类更小的问题？

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [CF1503A Balance the Bits](https://codeforces.com/problemset/problem/1503/A) | 两串相同的位置统一分配左右括号，不同的位置如何保证前缀都合法 |
| ☐ | [2026 ICPC 西安 J · Journey](https://qoj.ac/contest/4593#problem-J) | 首字符匹配相邻或末尾，连边后把剩下的两个单次出现值合并，保持每个值出现两次 |
| ☐ | [CF1304D Shortest and Longest LIS](https://codeforces.com/problemset/problem/1304/D) | 按连续不等号分段，固定一段极值后让剩余位置仍能用连续值域构造 |
