# 无三角形 snark 的局部不规则边着色

[English](README.md) · [下载 v0.2.0](https://github.com/averwyn/snark-coloring-notes/releases/tag/v0.2.0) · [论文目录](README.md#reading-guide) · [证明依赖图](docs/proof-map.md) · [复现说明](REPRODUCTION.md) · [自动验证](https://github.com/averwyn/snark-coloring-notes/actions/workflows/verify.yml) · [引用](CITATION.cff) · [使用许可](LICENSE)

**本仓库的计算机辅助证明覆盖二分指数至多 5 的全部无三角形 snark。** 图的总阶数、二边割和三边割两侧的图块大小均不受限制。[Botler 与 Lomenha 的猜想 2](https://arxiv.org/pdf/2612.37965#page=15) 对任意二分指数的情形仍未在这里解决。各稿均为 AI 辅助研究稿，未经外部同行评审。

这里的 snark 指有限、简单、连通、无桥、不能正常三边着色的三正则图，另要求没有三角形。允许四圈和二边割。二分指数是把图变成二分图最少要删去的边数。给边标 0 或 1，要求每条边两端的三个入射边标号之和不同，就等价于原问题中的局部不规则二边着色。

## 本次汇总的三条研究路线

| 问题 | 证明覆盖的范围 | 阅读入口 |
|---|---|---|
| 二分指数能推进到多少 | 至多 5，去掉了早期指数 5 稿件对小边割的限制。197,300 个初始状态中，程序覆盖 197,299 个。最后一个由正文第 8 节另证。 | [英文主稿](index-bounds/ThroughFive/ThroughFive.pdf) · [计算记录](index-bounds/ThroughFive/Reproduction.txt) · [中文说明](index-bounds/进展.md) |
| 无桥图块如何向父块传回边界状态 | 对满足端口假设的图块，若删去出口后再删至多一条边即可成为二分图，就能传回包含 P 或 N 的状态集合。各状态允许使用不同赋权。 | [合并稿定理 3](after-exit/AfterExit.pdf) · [分情形证明](after-exit/Proof-map.md) |
| 如何协同选择三类例外点 | 给出联合选取充分条件及余图分裂后的秩增量条件，另在无穷图族上确定所有最优数量组合。 | [最新英文稿](unified-selection/UnifiedSelection.pdf) · [中文说明](unified-selection/进展.md) · [选点程序](unified-selection/Select.py) |

无指数上限的工作还包括[指定独立集的最大流判据](index-bounds/FlowCriterion/FlowCriterion.pdf)、[余图分量的联合修正](index-bounds/OneSide/README.md)、[二端图块归约](unified-selection/EdgePieces.md)和 [Petersen 图块拼接](unified-selection/PairPoles.md)。这些结果各自有结构条件。

## 为什么需要三类例外点

固定一组最大割，把两侧记为 0 和 1。若某点的整数和奇偶性与侧标记不同，就称它为例外点。未割边的端点叫终端。删去终端得到余图，其中与终端相邻的点叫接点，其余叫内部点。以下每一行都对相应图族的每个最大割成立，各行的图族不同。

| 图的阶数 | 精确结果 | 证明 |
|---|---|---|
| $8k+14$，偶数 $k\ge2$ | 最少改动 $k$ 个点，全部改在终端上即可达到下界。 | [总改动数](index-bounds/ParityDistance/ParityDistance.pdf) |
| $144m+50$ | 余图至少改动 $m$ 个点，即使终端可以任意改动也一样，且下界可达。 | [余图下界](beyond-endpoints/BeyondEndpoints.pdf) |
| $240m+50$ | 终端至少改动 $13m$ 个，接点至少改动 $m$ 个，两个下界可以同时达到。 | [分类下界](interior-exceptions/InteriorExceptions.pdf) |
| $42m+34$ | 最少改动 $2m$ 个点。终端、接点、内部点的最优数量组合恰好是所有满足 $t+a+i=2m$ 且 $a\le t$ 的非负整数解。 | [最优组合](unified-selection/UnifiedSelection.pdf#page=5) |

这里 $m$ 为正整数。以上每族都有有效赋权，这些下界说明从最大割出发需要改多少点。例如 [160 阶图](unified-selection/Ring160.txt)最少改 6 个点，三类各改 2 个就能实现。程序按论文中的构造逐边赋权，再用线性方程独立求解，检查了 76、118、160、202 和 286 阶图的 [515 组最优组合与割](unified-selection/Reproduction.txt)。

在仓库根目录运行以下命令可检查文件、复现最新稿有限计算并打印这个 160 阶样例。前三条命令只用 Python 3.10 以上标准库。第四条需要支持 C++20 和 OpenMP 的 g++，包括指数 3、4、5 的完整复算。

```sh
python -B check_files.py
python -B unified-selection/verify.py
python -B unified-selection/Optimal.py 3 0 2 2
python -B index-bounds/reproduce.py --jobs 4
```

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

- 对总顶点数至多 18 的全部合格图块，原三项测试均成立。最小反例的阶数介于 19 和 60 之间。限定为两个端口时，下界为 20。
- 某些规模不限的图块已能延拓，包括满足指定双极序条件的图块和若干递归拼接族。对所有无桥图块能否统一传回 P 或 N，尚无一般证明。
- [二分指数为 3 的工作稿](https://github.com/averwyn/snarks-bipartite-index-three/releases/tag/v1.0.0)单独存放。此处的后续研究包括独立集、短路径、局部容量、混合边替换和指定出口问题。

## 使用许可

原创 Python 和 C++ 验证代码（含头文件）采用 [MIT 许可证](LICENSE-MIT)，同样适用于 v0.1.0 和 v0.2.0 压缩包中内容相同的代码。分发代码或其实质性部分时，请保留版权及许可声明。论文、独立文档、数据和证明证书保留权利，详见[许可范围](LICENSE)。

本仓库保留原验证包的文件及校验值。包内旧进展记录中的时间和公开状态以成稿时为准。当前各稿均由 OpenAI Codex 辅助研究、写作和复核，尚未经过外部同行评议。
