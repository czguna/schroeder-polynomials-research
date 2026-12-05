# Schröder 多项式研究

三篇论文署名为 **Chen ZG**（独立研究者），研究使用了 ChatGPT 和 Codex 辅助。[论文展示网站](https://czguna.github.io/schroeder-polynomials-research/) · [AI 辅助披露](AI_DISCLOSURE.md)

[研究索引](RESEARCH_INDEX.md) · [定理总表](THEOREMS.md) · [AI 研究代理导读](AGENTS.md) · [三篇论文 BibTeX](CITATIONS.bib)

大 Schröder 数 $S_j$ 见 [OEIS A006318](https://oeis.org/A006318)。令 $F_n(X)=\sum_{j=0}^nS_jX^{n-j}$，并记 $P(n)$ 为使它约化不可约的最小素数。没有见证时 $P(n)=+\infty$。Sun 的猜想要求每个 $n>2$ 都有 $P(n)<n(n+1)$。

**原猜想仍开放。本仓库包含阶段性数学定理、证明草稿、计算证书和部分形式化引理。** 三篇论文以预印本候选稿发布。[下载](https://github.com/czguna/schroeder-polynomials-research/releases/tag/v1.0.0-preprint) · [English](README.md)

| 论文 | 主要结果及适用范围 | 文件 |
| --- | --- | --- |
| **Schröder 多项式在有限域上的超线性非分裂范围与根数界** / *Superlinear Non-Splitting Ranges and Root Bounds for Schröder Polynomials over Finite Fields* | $n\ge10000,\ n<p\le n^{5/4}$ 时排除完全分裂整除。$n\ge160000$ 时在同一素数区间取得平方根级一次根缺额。另有适用于指定半对角线扩域、以及任意奇特征不同有效非零根的定理。沿用完整 v2 纸笔证明和本地审计。 | [PDF](papers/paper1/paper1.pdf) · [TeX](papers/paper1/paper1.tex) · [证明审计](papers/paper1/proof-audit.md) |
| **局部分歧、伽罗瓦群与 Schröder 多项式的不可约约化** / *Ramification, Galois Groups, and Irreducible Reductions of Schröder Polynomials* | 对奇素数 $m\ge5$ 的次数 $2m$，给出全局群二分和无见证的精确群论条件。当 $m\equiv1,3\bmod8$ 时有无上界的不可约见证。包含完整纸笔证明和本地审计。 | [PDF](papers/paper2/paper2.pdf) · [TeX](papers/paper2/paper2.tex) · [证明审计](papers/paper2/proof-audit.md) |
| **Schröder 多项式的数位结构与 Frobenius 分解** / *Digital Structure and Frobenius Factorization of Schröder Polynomials* | 对几乎所有 $n\le X$，排除 $p\equiv3\bmod4$ 且 $p\le\log X/(\log\log X)^2$ 的见证。奇素数幂次数 $q$ 在 $\mathbb F_{q^d}$ 中至多有 $2^{d+1}$ 个不同根。另给出因子数和特定轨道构造障碍。包含完整纸笔证明和本地审计。 | [PDF](papers/paper3/paper3.pdf) · [TeX](papers/paper3/paper3.tex) · [证明审计](papers/paper3/proof-audit.md) |

[阶段索引](research-notes/milestones/README.md)串起超线性非分裂、局部分歧和 Frobenius 数位对应的推进。[统一证明审计](audits/proof-audit.md)和[文献及原创性核查](audits/originality-and-literature.md)列出复核点和先例。

### 复现、引用与状态

从干净目录解压后，使用 Python 3.9 或更高版本运行 **python computation/tests/verify.py**。安装 Tectonic 后加 **--build** 可独立重编译三个文稿。Lean 的指定版本和复现命令见[复现说明](REPRODUCIBILITY.md)和[形式化状态](FORMALIZATION.md)。

原始二次见证上界、全次数无上界存在性和候选障碍群的实际出现均开放。主要定理尚未完整形式化，稿件尚未经外部同行评审。引用请写明论文标题、版本日期和定理号，署名待确认。公开后可按标题、定理或公式编号提供反馈。 [待确认引用文件](CITATION.cff) · [AI 辅助说明](AI_DISCLOSURE.md)
