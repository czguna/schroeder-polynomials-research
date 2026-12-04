# A006318 论文与本地发布准备报告

2026 年 12 月 4 日。本轮按冻结成果完成论文二、三的英文正文、证明复查、编译和复现材料，并收入第一篇论文 v2 的发布副本。Sun 的原猜想 $P(n)<n(n+1)$ 仍开放。

| 英文标题 | 核心定理与边界 | 文稿与核验 |
| --- | --- | --- |
| *Superlinear Non-Splitting Ranges and Root Bounds for Schröder Polynomials over Finite Fields* | $n\ge10000$ 的连续 $n^{5/4}$ 非分裂，固定 $c<2^{1/4}$ 的渐近推广，$n\ge160000$ 时的平方根级一次根缺额，指定半对角线扩域定理和不同有效非零根下界。 | [PDF](papers/paper1/paper1.pdf) · [正文源文件](papers/paper1/paper1.tex) · [证明审计](papers/paper1/proof-audit.md) |
| *Ramification, Galois Groups, and Irreducible Reductions of Schröder Polynomials* | 偶数判别式和根距离，次数 $2m$ 的局部群与全局二分，全部传递仿射根对群排除，以及无见证的实际群充要条件。对素数 $m\ge5,\ m\equiv1,3\bmod8$ 有无上界见证。完整分解群的陈述限于主线需要的局部作用。 | [PDF](papers/paper2/paper2.pdf) · [正文源文件](papers/paper2/paper2.tex) · [中文说明](papers/paper2/中文成果说明.md) · [证明审计](papers/paper2/proof-audit.md) |
| *Digital Structure and Frobenius Factorization of Schröder Polynomials* | 固定及增长素数窗口的候选密度，次数 $q=p^e$ 的精确全根对应，$\mathbb F_{q^d}$ 的 $2^{d+1}$ 根数界，互异因子数界及三种轨道构造障碍。 | [PDF](papers/paper3/paper3.pdf) · [正文源文件](papers/paper3/paper3.tex) · [中文说明](papers/paper3/中文成果说明.md) · [证明审计](papers/paper3/proof-audit.md) |

### 核验结果

历史冻结包的 SHA-256 已核对。三篇论文分别在临时目录编译，共逐页渲染了 25 页，并验证目录和引用链接。Python 证书可复算。八个 Lean 模块通过指定版本内核，覆盖范围见[形式化状态](FORMALIZATION.md)。完整定理以正文证明为依据。 [最终发布审计](release-audit.md) · [统一证明审计](audits/proof-audit.md) · [文献与原创性核查](audits/originality-and-literature.md)

最适合外部专家复查的是论文一的正特征零估计与逐点极点控制，论文二的混合特征 Hensel/Kummer 下降与群分类边界，以及论文三闭链交的零维性和投影纤维计数。Eu–Liu–Yeh 与 Cohen 两篇原文尚无可用全文，正文使用已核查的替代来源，不从摘要推断具体定理。障碍群尚无实际例子，全部次数的无上界存在性仍开放，主要定理尚未完整形式化，也没有外部同行审稿记录。

### 发布前决定

由用户确认作者姓名、机构或独立研究者身份、联系邮箱、最终 AI 声明，以及论文与代码各自的许可。仓库名称提议为 `schroeder-polynomials-research`，公开仓库地址已写入引用文件。包内已有中英文说明和反馈指引。 [许可选项](release/LICENSE-OPTIONS.md) · [AI 辅助声明候选](AI_DISCLOSURE.md) · [引用模板](CITATION.cff)
