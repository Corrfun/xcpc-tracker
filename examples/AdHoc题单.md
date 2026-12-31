# Ad Hoc 专项题单

交互与通信按原平台协议提交，双程序通信题在本地运行时需要配套的交互器。

## 01 从结果倒推操作

最后一次操作会留下什么痕迹？撤掉它以后，把已经无法观察到的部分当成任意值。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [CF1207B Square Filling](https://codeforces.com/problemset/problem/1207/B) | 枚举全为 1 的小方块，用覆盖结果反验原图 |
| ☐ | [CF2290F Value Counters](https://codeforces.com/problemset/problem/2290/F) | 把计数器写成左侧较小数个数减右侧较大数个数，消去左侧较大数后直接还原位置 |
| ☐ | [ABC216D Pair of Balls](https://atcoder.jp/contests/abc216/tasks/abc216_d) | 从暴露的颜色配对开始删除，检查是否会卡在环上 |
| ☐ | [CF2245D2 Construct an Array (Hard Version)](https://codeforces.com/problemset/problem/2245/D2) | 从绝对值最大的数倒推，它决定所有相邻限制的符号，反复剥去只连一种限制的点再分配绝对值 |
| ☐ | [ABC484D Move One Card Left](https://atcoder.jp/contests/abc484/tasks/abc484_d) | 对同一结果取首末不同位置作为唯一操作区间，数两端都发生变化的移法，原序列单算 |
| ☐ | [CF1618F Reverse](https://codeforces.com/problemset/problem/1618/F) | 从目标二进制串反推，判断翻转及末尾补位能留下哪些核心片段 |
| ☐ | [CF1644D Cross Coloring](https://codeforces.com/problemset/problem/1644/D) | 倒序看每次染色，判断是否至少留下一个可见格子 |
| ☐ | [CF1638D Big Brush](https://codeforces.com/problemset/problem/1638/D) | 倒着擦除同色方块，只重新检查与它相交的方块 |
| ☐ | [2024 CCPC 郑州 C · Middle Point](https://qoj.ac/contest/1873#problem-C) | 先把非零边长对应的坐标比例约分，用分母确定至少要平分几次，再从目标点倒推，每次把坐标翻倍并减去一个角点 |
| ☐ | [CF1819B The Butcher](https://codeforces.com/problemset/problem/1819/B) | 总面积和最长边给出候选外框。倒着找占满当前整行或整列的矩形，剥去它后用剩余长宽继续验证 |
| ☐ | [AGC063C Add Mod Operations](https://atcoder.jp/contests/agc063/tasks/agc063_c) | 相同输入必须对应相同输出。去重排序后安排模数让最大值绕回零，把操作看成删掉末尾间距、在开头插入新间距，倒推目标间距 |

## 02 操作不变量

先把一步操作写成对差分、排列或配对关系的影响。

### 把操作改写成相邻交换

原数组上的操作同时改了多个值，试着换成差分、相邻异或或交替变号。化为交换后，再看哪些元素能互相越过。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [CF2278E Swap and Negate](https://codeforces.com/problemset/problem/2278/E) | 按下标奇偶给数组交替变号，把交换并取反还原成普通相邻交换，再分配正负号位置 |
| ☐ | [ARC189B Minimize Sum](https://atcoder.jp/contests/arc189/tasks/arc189_b) | 把坐标换成相邻间距，翻折只交换相隔两位的间距，奇偶两组分别排序 |
| ☐ | [CF2252D Array Replacement](https://codeforces.com/problemset/problem/2252/D) | 修改一个数等价于交换两侧差分，只有同奇偶差分能换，在每个连续同奇偶段内排序 |
| ☐ | [ARC216A Reversi 3](https://atcoder.jp/contests/arc216/tasks/arc216_a) | 先取相邻异或，再翻转偶数位，把操作变成交换相邻的 01，检查首位并按顺序配对所有 1 |
| ☐ | [ARC203B Swap If Equal Sum](https://atcoder.jp/contests/arc203/tasks/arc203_b) | 交换等和区间保持总和，找能将两个串化到同一标准形的局部交换，单独检查 1 不足两个的情形 |
| ☐ | [AGC052B Tree Edges XOR](https://atcoder.jp/contests/agc052/tasks/agc052_b) | 把边权写成两端点权的异或。利用点数为奇数，把全部点权的异或固定成零，这时一次操作正好交换相邻两点的权值 |

### 交换后仍然绑定的关系

一次操作会同时移动哪些对象？先找始终不能拆开的组，再看组内方向和整个排列的奇偶性。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [CF1365F Swaps Again](https://codeforces.com/problemset/problem/1365/F) | 对称位置总是一起移动，区分整对置换和对内翻转 |
| ☐ | [CF1983D Swap Dilemma](https://codeforces.com/problemset/problem/1983/D) | 两个排列同步交换，比较置换奇偶性 |
| ☐ | [ABC296F Simultaneous Swap](https://atcoder.jp/contests/abc296/tasks/abc296_f) | 两边的交换共用一个下标，试着让一边复原而另一边完成三循环，再考虑重复元素对奇偶性的影响 |

### 操作前后不变的计数

先找两类元素的数量或数量差，再检查能否继续操作，判断哪些终态可达。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [2024 ICPC 南京 B · Birthday Gift](https://qoj.ac/contest/1828#problem-B) | 偶数位取反，把删两个相同字符变成各删一个 0 和 1。每次删两位，后缀下标奇偶性不变 |
| ☐ | [2025 ICPC 武汉 E · Magic Trick](https://qoj.ac/contest/2609#problem-E) | 把一对差 1 的数当作可平移的跳板，让其他数每次移动 2。检查起点和终点是否都有跳板，单独处理零次操作 |
| ☐ | [2025 ICPC 沈阳 K · Relay Jump](https://qoj.ac/contest/2641#problem-K) | 一次跳跃使坐标总和的变化恰为激活点坐标变化的两倍。用初末状态的向量等式直接求最后一只青蛙 |
| ☐ | [AGC074B Swap if Equal Length and Sum](https://atcoder.jp/contests/agc074/tasks/agc074_b) | 交换等长等和的两段会保留一的总数和逆序对数。跟踪较少的那种字符，构造每次至少多对齐一个位置的交换 |

## 03 二分答案

假设答案已经给出，重新描述每个元素能带来的贡献。特别留意严格过半和恰好一半的区别。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [CF1486D Max Median](https://codeforces.com/problemset/problem/1486/D) | 中位数下界化成正负一，长度下限对应可选前缀范围 |
| ☐ | [2023 CCPC 桂林 M · Flipping Cards](https://qoj.ac/contest/1404#problem-M) | 固定中位数门槛，把每张牌翻面前后的达标差看作区间收益 |
| ☐ | [CF1843E Tracking Segments](https://codeforces.com/problemset/problem/1843/E) | 二分操作次数，每个区间只检查被点亮的位置是否过半 |
| ☐ | [2026 ICPC 成都 K · Keep Your Distance](https://qoj.ac/contest/4607#problem-K) | 下一步只要求离得足够远，前一层的可行坐标需要保留哪些极值 |
| ☐ | [2024 CCPC 郑州 M · Rejection Sampling](https://qoj.ac/contest/1873#problem-M) | 提出所有元素都不选的公共概率，剩下每项只看选中与落选的概率比。二分公共比例系数的对数，让概率和达到指定值 |

## 04 构造题

先找必须保留的部分和可以自由调整的部分，构造完再核对边界和操作次数。

### 先安排骨架，再补剩余位置

找出限制最多的点或最难安放的数，先让其余位置服从同一种规则，再处理少量例外。

相关阅读　[构造题方法总汇](https://www.luogu.com.cn/article/o9mj50m1)

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [CF1627C Not Assigning](https://codeforces.com/problemset/problem/1627/C) | 从度数为三的点推出矛盾，在路径上交替赋质数 |
| ☐ | [CF1559C Mocha and Hiking](https://codeforces.com/problemset/problem/1559/C) | 找到能把额外顶点插入有向链的位置，单独处理首尾 |
| ☐ | [CF1497C2 k-LCM (hard version)](https://codeforces.com/problemset/problem/1497/C2) | 先拆出若干个 1，把剩余问题压到三个数 |
| ☐ | [2025 ICPC 南京 C · Distributing Candies](https://qoj.ac/contest/2581#problem-C) | 小于 n 的正因子有多大，两项之和要达到 n 时还有多少选择 |
| ☐ | [2025 ICPC 成都 A · A Lot of Paintings](https://qoj.ac/contest/2567#problem-A) | 把四舍五入反推成半开区间，选公共分母后分配剩余量 |
| ☐ | [2025 CCPC 济南 K · Card Game](https://qoj.ac/contest/2693#problem-K) | 找第一张牌不可避免的失分，再安排后手出牌达到下界 |
| ☐ | [2025 ICPC 沈阳 F · The Bond Beyond Time](https://qoj.ac/contest/2641#problem-F) | 不相邻时让两点都成为汇点。相邻时把两人引向同一个无弦环，沿环固定方向，检查入口处是否可能走岔 |
| ☐ | [CF2071C Trapmigiano Reggiano](https://codeforces.com/problemset/problem/2071/C) | 以陷阱为根，按深度从大到小安排奶酪。证明每处理完一层，老鼠的深度都不会超过这一层 |
| ☐ | [AGC055A ABC Identity](https://atcoder.jp/contests/agc055/tasks/agc055_a) | 把原串等分成三段，每段各取一个字符凑成三种不同字母。把顺序相同的三元组归到同一条子序列，只会用到六种排列 |
| ☐ | [AGC066A Adjacent Difference](https://atcoder.jp/contests/agc066/tasks/agc066_a) | 棋盘染色后让两色格子分别靠近两种余数，模数取距离下限的两倍。交换两种余数后每格的两次代价和固定，取较省的一种 |
| ☐ | [AGC070A Multiples in the String](https://atcoder.jp/contests/agc070/tasks/agc070_a) | 找一个单位分数，让长除法的余数遍历所有非零余数。把循环节首尾相接，利用不同倍数对应循环移位，一次容纳所有需要的数字串 |
| ☐ | [AGC075A Divide Grid](https://atcoder.jp/contests/agc075/tasks/agc075_a) | 用副对角线把网格分成两个对称三角形，分别填零和一。对角线交替填色，再用二项式系数的奇偶项和比较两边新增的路径数 |

### 按位构造，避免互相干扰

先写出每一位必须满足的条件。若不同部分组合后会多出不希望的结果，试着用额外高位把它们隔开。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [CF1325D Ehab the Xorcist](https://codeforces.com/problemset/problem/1325/D) | 按异或与总和的差分类，依次判断零个到三个数能否实现 |
| ☐ | [CF2271C XOR Problem](https://codeforces.com/problemset/problem/2271/C) | 改为构造前缀异或序列，比较同值第几次出现时收益归零，再安排相邻异或不超过上界 |
| ☐ | [ARC231B Three Mex](https://atcoder.jp/contests/arc231/tasks/arc231_b) | 先放入两个 mex 强制存在的数，检查是否已异或出禁值，再用同一个新高位补齐缺少的结果 |
| ☐ | [CF1630A And Matching](https://codeforces.com/problemset/problem/1630/A) | 利用互补数配对清空按位与，只改少数几对补出目标 |
| ☐ | [2024 CCPC 哈尔滨 A · Build a Computer](https://qoj.ac/contest/1817#problem-A) | 沿区间两端的二进制前缀分叉。一旦剩余位可以任填，就让相同剩余长度的路径共用一段子图 |
| ☐ | [AGC081B Simultaneous Reflection](https://atcoder.jp/contests/agc081/tasks/agc081_b) | 把多次反射写成初始坐标带符号再加两倍的交错和。所有对象共用一串反射中心，各自按二进制里连续的一选择参与哪些轮次 |
| ☐ | [AGC050A AtCoder Jumper](https://atcoder.jp/contests/agc050/tasks/agc050_a) | 让每次点击对应二进制末尾追加零或一，再对页数取模。固定步数后所有可达编号覆盖一段连续整数，用区间长度证明能到任意页 |

### 把操作次数压到上限内

先找一组足以完成任务的基本操作，再给出最坏次数。若有两种对称方案，比较各自在哪种输入上更省。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [CF1854A1 Dual (Easy Version)](https://codeforces.com/problemset/problem/1854/A1) | 先统一符号，再决定从哪一端做累加 |
| ☐ | [CF1854A2 Dual (Hard Version)](https://codeforces.com/problemset/problem/1854/A2) | 分别核算两种统一符号方案的操作数，卡住更紧的上限 |
| ☐ | [ARC218C Amidakuji](https://atcoder.jp/contests/arc218/tasks/arc218_c) | 交互先给出循环移位和交换前两项，用它们模拟冒泡排序，再对逆排列操作以生成目标排列 |
| ☐ | [CF2158D Palindrome Flipping](https://codeforces.com/problemset/problem/2158/D) | 利用翻转回文段可以撤销，把起点和终点都变成全零串。先找两个相邻相同字符，再通过翻转整段让同色块向两侧扩张 |
| ☐ | [AGC058A Make it Zigzag](https://atcoder.jp/contests/agc058/tasks/agc058_a) | 盯住最左边不满足要求的相邻对。再往右看一个元素，决定交换哪一对，保证每次至少推进两个位置 |
| ☐ | [AGC076B Split and Reverse](https://atcoder.jp/contests/agc076/tasks/agc076_b) | 先用最左的零和最右的一限制两组如何划分，判定一次能否排好。若不行，先整理出能用一次操作收尾的局面 |
| ☐ | [AGC077A Reverse A…B](https://atcoder.jp/contests/agc077/tasks/agc077_a) | 合法翻转使正串字典序变大、反串字典序变小。用这两个方向的首个不同位置确定两端限制，再构造满足次数上限的翻转序列 |

## 05 局部拼接构造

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
| ☐ | [CF2092D Mishkin Energizer](https://codeforces.com/problemset/problem/2092/D) | 优先补次数最少的字母。找不到允许插入它的相邻对时，先插另一个字母创造缺口，再检查两步后最多和最少次数的差 |
| ☐ | [AGC056A Three Cells per Row and Column](https://atcoder.jp/contests/agc056/tasks/agc056_a) | 每行循环放三个连续黑格，让每列也恰好出现三次。统计跨过行尾时多出来的连通块，再交换整行把它们接回去 |
| ☐ | [AGC041C Domino Quality](https://atcoder.jp/contests/agc041/tasks/agc041_c) | 先搜出若干种小方阵，让每行每列接触的骨牌数相同。质量相同的方阵可以沿对角线拼接，再证明这些边长足以覆盖目标规模 |

## 06 归纳构造

先让两个位置配对。删掉它们以后，剩下的限制能否改写成同一类更小的问题？

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [ARC220A Sum of Reciprocals of Squares](https://atcoder.jp/contests/arc220/tasks/arc220_a) | 将一个平方倒数拆成四个相同的平方倒数，长度增加三，按模三分别准备初始构造 |
| ☐ | [CF1503A Balance the Bits](https://codeforces.com/problemset/problem/1503/A) | 两串相同的位置统一分配左右括号，不同的位置如何保证前缀都合法 |
| ☐ | [ARC227B Know Your Place](https://atcoder.jp/contests/arc227/tasks/arc227_b) | 暂时移走所有最大值，递归排好更小的数，再把最大值整批插到满足左侧较小元素个数的位置 |
| ☐ | [2026 ICPC 西安 J · Journey](https://qoj.ac/contest/4593#problem-J) | 首字符匹配相邻或末尾，连边后把剩下的两个单次出现值合并，保持每个值出现两次 |
| ☐ | [CF1304D Shortest and Longest LIS](https://codeforces.com/problemset/problem/1304/D) | 按连续不等号分段，固定一段极值后让剩余位置仍能用连续值域构造 |
| ☐ | [AGC080B Equally Binary Tree](https://atcoder.jp/contests/agc080/tasks/agc080_b) | 复制一棵较小的树并整体平移权值，再交换两棵树上半部分对应的层。按高度奇偶处理根的权值，使每条根叶路径的增量尽量一致 |
| ☐ | [AGC031C Differ by 1 Bit](https://atcoder.jp/contests/agc031/tasks/agc031_c) | 每次翻一位都会改变一的个数的奇偶性。选起终点不同的一位把超立方体分成两半，构造一对相邻的过渡点递归拼接 |

## 07 交互题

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
| ☐ | [2026 CCPC 荆州 G · Gentleman’s Agreement](https://qoj.ac/contest/5584#problem-G) | 先用比较决策树限制最多能猜中的数，再随机平移环形候选区间，让每个数入选概率相同。按数值顺序找中位候选 |

### 用回答编码未知量

先数清有多少种情况需要区分，再让不同未知量对应不同的回答序列。若只问一次，就看回答本身能取多少个值。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [ABC337E Bad Juice](https://atcoder.jp/contests/abc337/tasks/abc337_e) | 一次提交全部分组，用最少的二进制回答区分 N 个位置 |
| ☐ | [CF2287A2 Yukari Yakumo and the Boundary Stones (Hard Version)](https://codeforces.com/problemset/problem/2287/A2) | 一次询问要区分 n+1 种初态，设计重复指令块，让最优前缀停在哪一块对应初始强度为二的石头数 |
| ☐ | [CF1167B Lost Numbers](https://codeforces.com/problemset/problem/1167/B) | 最多 4 问，枚举排列并用已知乘积排除候选 |
| ☐ | [CF1665D GCD Guess](https://codeforces.com/problemset/problem/1665/D) | 30 问，从低位向上构造两个偏移量，让 gcd 暴露下一位 |
| ☐ | [CF2077B Finding OR Sum](https://codeforces.com/problemset/problem/2077/B) | 两次询问分别把奇数位和偶数位置一。减去已知贡献后，每个保留位和旁边的进位合起来记录这一位有几个一 |

### 用重叠询问消去未知量

让几次询问共用一部分对象，先求差值或相对关系，再找一个能确定绝对值的额外条件。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [CF1556D Take a Guess](https://codeforces.com/problemset/problem/1556/D) | 最多 2n 问，用 AND 与 OR 求两数和，前三个位置联立 |
| ☐ | [ABC313D Odd or Even](https://atcoder.jp/contests/abc313/tasks/abc313_d) | 最多 N 问，每次恰选奇数 K 个位置，先求相对关系再定绝对值 |
| ☐ | [ARC192C Range Sums 2](https://atcoder.jp/contests/arc192/tasks/arc192_c) | 固定一点问一圈，区间和最大的一端必在边界。换到该端重问，用前缀差还原权值 |
| ☐ | [2025 ICPC 武汉 H · Restore the Array](https://qoj.ac/contest/2609#problem-H) | 至多 2n−2 问，把最大异或返回值还原成叶子，安排未知分支的探索顺序 |

### 每次询问排除一批候选

不必还原所有信息。证明每次回答至少能排除谁，再按最不利的回答顺序估算总次数。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [CF2300E Pochita the Rock!](https://codeforces.com/problemset/problem/2300/E) | 只有最小值能区分最大和次大，先用一个基准分组，再跨组询问，每次排除一个极值候选 |
| ☐ | [ARC233A Strange Subset Sum](https://atcoder.jp/contests/arc233/tasks/arc233_a) | 先按和为 N 的互补对分类，利用集合大小只查较小一组的补数，再证明无二元解时只需考虑三元解 |
| ☐ | [2026 ICPC 成都 H · Hidden Order](https://qoj.ac/contest/4607#problem-H) | 至多 2n−3 问，严格大于返回否时还可能相等，按自适应回答验算 |

### 图上移动与询问预算

区分实际走过的边和发出的询问。要求最少次数时，尝试把每次提问当作一条可用边。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [CF2258C Far Cities](https://codeforces.com/problemset/problem/2258/C) | 两次找最远点，只问距离能否超过当前纪录，成功后逐次抬高阈值，用纪录总增量控制询问数 |
| ☐ | [ABC305F Dungeon Explore](https://atcoder.jp/contests/abc305/tasks/abc305_f) | 最多移动 2N 次，把回溯也计入预算，到达终点立即停止 |
| ☐ | [CF1534D Lost Tree](https://codeforces.com/problemset/problem/1534/D) | 至多 ⌈n/2⌉ 问，选奇层或偶层补齐边，记得根已经问过 |
| ☐ | [ABC355E Guess the Sum](https://atcoder.jp/contests/abc355/tasks/abc355_e) | 必须达到最少询问次数，把合法区间当成前缀下标之间的边 |
| ☐ | [2024 ICPC 沈阳 G · Guess the Polygon](https://qoj.ac/contest/1865#problem-G) | 最多 n−2 问，利用相邻横坐标间截长的线性变化求面积 |

## 08 通信题

分别写出发送方和接收方的输入。先想接收方怎样唯一解码，再反推编码，尤其要检查重排、映射以后还看得见什么。

| 完成 | 题目 | 主要训练点 |
| :---: | --- | --- |
| ☐ | [2026 CCPC 长春 I · 事不过三](https://qoj.ac/contest/4582/problem/22918) | 发送 n 位串，接收端只见长度不超过 ⌊3n/2⌋ 的无三连串，检查分块交界 |
| ☐ | [2026 辽宁省赛 M · 猫猫虫想吃麦香鱼 2](https://qoj.ac/contest/4707/problem/25517) | 编码三层以内的树，至多传 n−1 个不超过 n−1 的数，利用已知 BFS 顺序 |
| ☐ | [CF2284D The Theorem of Two Cans](https://codeforces.com/problemset/problem/2284/D) | 用与顶点一是否同色传递比特，证明改边保持二分图的两侧划分，用非二分图编码无法连通的特例 |
| ☐ | [2026 ICPC 成都 I · Invisible Edges](https://qoj.ac/contest/4607#problem-I) | 森林每点只留一个 1 到 2n 的标号，重编号后如何从标号恢复父子关系 |
| ☐ | [2026 ICPC 深圳邀请赛 H · Telepathy](https://qoj.ac/contest/3588#problem-H) | 只能往小集合里加一个数，接收方从打乱后的集合中认出新增元素 |
| ☐ | [UCup 4-13 Ōokayama K · Two-Way Communication](https://qoj.ac/contest/2921#problem-K) | 两人各有一个 64 位数，合计最多发送 76 位，双方都要知道较小值 |
| ☐ | [2025 ICPC 沈阳 C · Buggy Painting Software II](https://qoj.ac/contest/2641#problem-C) | 用每种符号各三次的 3m 长序列传一个数，接收方只见任意非平凡二划分后的结果 |
| ☐ | [2026 ICPC 西安 K · Kikai No Tsubasa](https://qoj.ac/contest/4593#problem-K) | 已知一组合法排列，最多传 500000 位，对方只需构造任意一组合法解 |
