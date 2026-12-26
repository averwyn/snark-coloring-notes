# 无三角形 snark 的局部不规则边着色

[English](README.md) · [最新英文稿](prescribed-exits/Exit.pdf) · [反例边表](prescribed-exits/obstruction/G60.txt) · [验证记录](prescribed-exits/verified.txt) · [下载论文与验证包](https://github.com/averwyn/snark-coloring-notes/releases/tag/v0.1.0)

**指定出口 7 未必能延拓。** [上一篇工作稿第 14 页](joint-extension/Joint.pdf#page=14)提出，给定其他端口的允许集合 P，指定出口能否分别满足外侧的 0、3、7 三种状态。最新稿给出一个 60 阶反例，并将它推广到 60、88、116 等所有 60 + 28m 阶，其中 m 为非负整数。

[Botler 与 Lomenha 的猜想 2](https://arxiv.org/pdf/2612.37965#page=15)讨论整张无三角形 snark 是否总能用两种颜色实现局部不规则边着色。上述反例的两个端口直接相连后，整图仍有满足要求的着色，最长混合路径仅有 4 个顶点。**一般猜想仍未解决。**

[定理依赖图](docs/proof-map.md) · [复现说明](REPRODUCTION.md) · [自动验证记录](https://github.com/averwyn/snark-coloring-notes/actions/workflows/verify.yml) · [引用](CITATION.cff) · [使用许可](LICENSE) · [更新记录](CHANGELOG.md)

图中实线表示证明用到的结果，虚线表示问题来源。自动验证检查七份清单和最新论文的反例、无解证书及切宽归纳。完整枚举需手动触发。其余论文的复核入口见英文目录。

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

使用 `python -B prescribed-exits/verify.py --cert` 可另查无解证书和切宽归纳。换成 `--full` 可复核最新稿的全部有限计算。两者还需兼容 GNU 的 C++20 编译器。其他论文各有独立的验证入口，见[英文目录](README.md#reading-guide)。

## 目前的界限

- 对总顶点数至多 18 的全部合格图块，原三项测试均成立。最小反例的阶数介于 19 和 60 之间。限定为两个端口时，下界为 20。
- 某些规模不限的图块已能延拓，包括满足指定双极序条件的图块和若干递归拼接族。对所有无桥图块能否统一传回 P 或 N，尚无一般证明。
- [二分指数为 3 的工作稿](https://github.com/averwyn/snarks-bipartite-index-three/releases/tag/v1.0.0)单独存放。此处的后续研究包括独立集、短路径、局部容量、混合边替换和指定出口问题。

## 使用许可

原创 Python 和 C++ 验证代码（含头文件）采用 [MIT 许可证](LICENSE-MIT)，同样适用于 v0.1.0 压缩包中内容相同的代码。分发代码或其实质性部分时，请保留版权及许可声明。论文、独立文档、数据和证明证书保留权利，详见[许可范围](LICENSE)。

本仓库保留原验证包的文件及校验值。包内旧进展记录中的时间和公开状态以成稿时为准。当前各稿均由 OpenAI Codex 辅助研究、写作和复核，尚未经过外部同行评议。
