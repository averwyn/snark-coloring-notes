# 无三角形 snark 的局部不规则边着色

[English](README.md) · [中文概览 PDF](docs/Progress-zh-CN.pdf) · [下载 v0.3.0](https://github.com/averwyn/snark-coloring-notes/releases/tag/v0.3.0) · [论文目录](README.md#reading-guide) · [证明依赖图](docs/proof-map.md) · [复现说明](REPRODUCTION.md) · [自动验证](https://github.com/averwyn/snark-coloring-notes/actions/workflows/verify.yml) · [引用](CITATION.cff) · [使用许可](LICENSE)

**本仓库的计算机辅助证明覆盖二分指数至多 6 的全部无三角形 snark。** [本次新稿](through-six/ThroughSix.pdf)证明恰好为 6 的情形，[此前的论文](index-bounds/ThroughFive/ThroughFive.pdf)覆盖至多 5 的情形。两者都不限制图的总阶数，允许四圈和二边割。[Botler 与 Lomenha 猜想 2](https://arxiv.org/pdf/2612.37965#page=15) 的一般情形仍未在这里解决。各稿均为 AI 辅助研究稿，未经外部同行评审。

[下载完整汇总包](https://github.com/averwyn/snark-coloring-notes/releases/download/v0.3.0/Snark-Checkpoint.zip) · [下载文件校验值](https://github.com/averwyn/snark-coloring-notes/releases/download/v0.3.0/SHA256SUMS.txt) · [指数 6 中文说明](through-six/Progress.md) · [双侧匹配中文说明](mixed-leaves/Progress.md)

这里的 snark 指有限、简单、连通、无桥、不能正常三边着色的三正则图，另要求没有三角形。二分指数是把图变成二分图最少要删去的边数。给每条边标 0 或 1，把每个顶点接触的三个数相加。让每条边两端的整数和不同，就等价于找到局部不规则二边着色。

## 二分指数 6 验证到了哪一步

选取二分指数为 6 的图，固定一个最大割。六条未割边在两侧的数量只能是 6 与 0 或 3 与 3。英文稿第 3 节把这两种情形归纳为 1,024,868 种边界布局，加入奇偶选择后得到 19,493,767 个初始状态。一个状态可以代表任意阶的图。为什么这些分支能覆盖所有延拓失败的情形，见[正文第 5、6 节](through-six/ThroughSix.pdf#page=5)。

| 程序 | 核验范围与记录 |
|---|---|
| 第一套 | 全部 19,493,767 个状态通过。四轮后待处理数依次为 2,354、73、2、0。[证明依赖](through-six/Proof-map.md) · [运行记录](through-six/Reproduction.txt) |
| 第二套 | 暂停时已通过 14,634,069 个不同状态，占 75.07%。尚有 4,859,698 个未核完，其中 950 个需要重试。[复核统计](through-six/SecondStatus.txt) · [分批进度](through-six/Recorded/Checkpoint.tsv) · [重试清单](through-six/Recorded/Pending.tsv) |

主证明使用第一套完整运行。第二套共用候选方案的生成逻辑，另写了判断能否通过的代码。自动检查会核对两份记录，完整重算方法见[复现说明](REPRODUCTION.md#index-six)。

## 不限制二分指数时，哪些图只需三个例外点

选一个割，给两侧分别标记 0 和 1。这里不要求割最大。若顶点的整数和与侧标记的奇偶性不同，就称它为例外点。未割边的端点叫终端。要求未割边互不共端点，且终端之间没有其他边。删去全部终端后，余图必须非空且连通。在余图中度为 2 且不在任何圈上的点称为割接点。

[双侧匹配定理 1](mixed-leaves/MixedLeaves.pdf) 允许两侧都有任意多条未割边。在上述前提下，只要满足以下任意一项，就存在至多三个例外点的合法赋权。

- 至多一个终端的两个余图邻点都是割接点。
- 余图中的割接点总数至多为 7。

[70 阶样例](mixed-leaves/Example70.txt)的二分指数为 12。它的最大割除交换两侧外唯一，最少需要三个例外点。按文件从 0 开始的编号，例外点为 10、12、14，整数和分别是 1、1、0。[第 8 节](mixed-leaves/MixedLeaves.pdf#page=10)证明了一个无限图族都恰好需要三个。原猜想没有限制例外点数。

## v0.3.0 新增的六篇论文

| 英文稿 | 结论与验证入口 |
|---|---|
| [二分指数 6](through-six/ThroughSix.pdf) | 任意阶的计算机辅助证明。[复现方法](through-six/README.md) |
| [双侧匹配](mixed-leaves/MixedLeaves.pdf) | 上述两个充分条件和恰需三个例外点的图族。[程序和样例](mixed-leaves/README.md) |
| [单侧匹配](three-changes/ThreeChanges.pdf) | 未割边为同一侧的匹配、余图非空且连通时，无须限制割接点数，三个例外点就够。[中文说明](three-changes/Progress.md) |
| [五至六个余图分量](five-and-six/FiveAndSix.pdf) | 在诱导匹配、各分量无桥且最小度至少为 2、奇偶差可集中到一个分量等条件下，至多五个分量时原割只需一个例外点，六个分量时允许换割仍能赋权。[完整条件](five-and-six/Progress.md) |
| [二、三出口图块](small-ports/SmallPorts.pdf) | 在固定二分指数的最小反例中，满足隐藏图块条件时，顶点数分别至多为 8 和 9。这项归约用于指数 6 的证明。[中文说明](small-ports/Progress.md) |
| [四出口图块](four-ports/FourPorts.pdf) | 隐藏图块内部有桥时至多 10 个顶点。无桥且超过 10 个顶点时，至多剥去 8 个顶点可得到满足更强条件的核心。核心本身尚无已证上界。[中文说明](four-ports/Progress.md) |

隐藏图块是相对于最大割而言，内部边和向外的边全部跨割的连通诱导子图。完整汇总包收录以上六篇新稿及[指数至多 5](index-bounds/ThroughFive/ThroughFive.pdf)、[三类例外点的联合选取](unified-selection/UnifiedSelection.pdf)两篇旧稿和配套程序。另有[指定独立集的最大流判据](index-bounds/FlowCriterion/FlowCriterion.pdf)、[余图分量的联合修正](index-bounds/OneSide/README.md)、[二端图块归约](unified-selection/EdgePieces.md)和 [Petersen 图块拼接](unified-selection/PairPoles.md)。

## 为什么需要三类例外点

删去终端后，余图中与终端相邻的点叫接点，其余叫内部点。以下每一行都对相应图族的每个最大割成立，各行的图族不同。

| 图的阶数 | 精确结果 |
|---|---|
| $8k+14$，偶数 $k\ge2$ | 最少改动 $k$ 个点，[全部改在终端上即可达到下界](index-bounds/ParityDistance/ParityDistance.pdf)。 |
| $144m+50$ | 余图至少改动 $m$ 个点，即使终端可以任意改动也一样，且[下界可达](beyond-endpoints/BeyondEndpoints.pdf)。 |
| $240m+50$ | 终端至少改动 $13m$ 个，接点至少改动 $m$ 个，[两个下界可以同时达到](interior-exceptions/InteriorExceptions.pdf)。 |
| $42m+34$ | 最少改动 $2m$ 个点。终端、接点、内部点的[最优数量组合](unified-selection/UnifiedSelection.pdf#page=5)恰好是所有满足 $t+a+i=2m$ 且 $a\le t$ 的非负整数解。 |

这里 $m$ 为正整数。以上每族都有有效赋权，这些下界说明从最大割出发需要改多少点。例如 [160 阶图](unified-selection/Ring160.txt)最少改 6 个点，三类各改 2 个就能实现。程序按论文中的构造逐边赋权，再用线性方程独立求解，检查了 76、118、160、202 和 286 阶图的 [515 组最优组合与割](unified-selection/Reproduction.txt)。

## 核对记录与样例

从仓库根目录运行以下命令，只需启用断言的 Python 3.10 或更新版本。第二、三条命令分别核对指数 6 的首套完整记录和第二套部分记录。最后一条打印三类各改两个点的 160 阶样例。

```sh
python -B check_files.py
python -B through-six/Audit.py --engine first
python -B through-six/Partial.py
python -B mixed-leaves/Verify.py
python -B unified-selection/verify.py
python -B unified-selection/Optimal.py 3 0 2 2
```

若只下载了汇总包，解压后进入 Snark-Checkpoint 目录，运行 `python -B VerifyArchive.py`。若要从头重算指数 6 的第一套推导，在仓库根目录运行 `python -B through-six/Reproduce.py --full --engine first --jobs 4`，需要支持 C++20 和 OpenMP 的 GNU g++，可能耗时数小时。此前的指数 3 至 5 仍使用 `python -B index-bounds/reproduce.py --jobs 4`。

## 从指定出口反例到 P 或 N

[旧稿第 14 页](joint-extension/Joint.pdf#page=14)提出，若其他端口允许集合 P，指定出口能否分别满足外侧的 0、3、7 三种状态。[60 阶图块及其无穷推广](prescribed-exits/Exit.pdf)排除了状态 7 的普遍可行性。两个端口直接相连后，整图仍有符合要求的着色。

后续依次研究了 [P 或 N 两种状态](exit-states/PN.pdf)、[出口容量](exit-capacities/ExitCapacity.pdf)、[双端同时饱和](double-saturation/Double.pdf)、[一条特殊边](one-odd-edge/OddEdge.pdf)、[重复接点](repeated-contacts/Repeated.pdf)与[相对颜色固定](fixed-contacts/Fixed.pdf)。这些情形的最终适用条件以 [AfterExit](after-exit/AfterExit.pdf) 为准。所有图块均可传回 P 或 N 的一般断言仍待证明。

## 复核 60 阶反例

给顶点 0 施加输入集合 P。顶点 59 是出口，指定状态在出口外侧的另一端。每次测试允许分别选择着色。

| 指定的外侧状态 | 出口自身的兼容编号 | 能完成整块的编号 |
|---|---|---|
| 0 | 1 至 10 | 1 至 4、6 至 10 |
| 3 | 0、9、10 | 9、10 |
| 7 | 0、5 | 无 |

对整个反例族，另一端的输入集合只要含有 1、2、16、17 中任一状态，就能让出口 7 延拓，反之亦然。P 排除了这四个编号，另一集合 N 允许 2 和 17。这给出一种替代思路，允许不同图块分别向父块提供 P 或 N。

使用 Python 3.10 或以上版本，在仓库根目录运行以下命令即可复算反例及重复构造，仅需标准库。

```sh
python -B prescribed-exits/obstruction/check.py
python -B prescribed-exits/obstruction/series.py
```

使用 `python -B prescribed-exits/verify.py --cert` 可另查无解证书和切宽归纳。换成 `--full` 可复核指定出口稿的全部有限计算。两者还需兼容 GNU 的 C++20 编译器。其他论文各有独立的验证入口，见[英文目录](README.md#reading-guide)。

## 目前的界限

- 二分指数从 7 起，仍有图不在已有充分条件内。双侧匹配证明中的两个数字条件都不成立时，不能据此断言有反例。
- 对总顶点数至多 18 的全部合格图块，原三项测试均成立。最小反例的阶数介于 19 和 60 之间。限定为两个端口时，下界为 20。
- 某些规模不限的图块已能延拓，包括满足指定双极序条件的图块和若干递归拼接族。对所有无桥图块能否统一传回 P 或 N，尚无一般证明。
- [二分指数为 3 的工作稿](https://github.com/averwyn/snarks-bipartite-index-three/releases/tag/v1.0.0)单独存放。此处的后续研究包括独立集、短路径、局部容量、混合边替换和指定出口问题。

## 使用许可

原创 Python 和 C++ 验证代码（含头文件）采用 [MIT 许可证](LICENSE-MIT)，同样适用于各版压缩包中内容相同的代码。分发代码或其实质性部分时，请保留版权及许可声明。论文、独立文档、数据和证明证书保留权利，详见[许可范围](LICENSE)。

本仓库保留原验证包的文件及校验值。包内旧进展记录中的时间和公开状态以成稿时为准。当前各稿均由 OpenAI Codex 辅助研究、写作和复核，尚未经过外部同行评议。
