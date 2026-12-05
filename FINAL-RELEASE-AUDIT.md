# A006318 最终发布前审计

2026-12-05。决定为 **本地发布候选包通过技术与文献定位核验，等待用户确认公开事项**。此审计核对刊载陈述、格式、来源和分发字节。没有开展新数学研究，没有对证据作外部数学验证，也没有改写三篇论文的结论。

## 1. 冻结基线与完整性

- 重新读取 discoverability-v1 的 117 条清单，逐项核对原目录和原 ZIP 内的两份字节，检查了 ZIP 文件集合、内部清单和外部 SHA-256。原包留存。
- 从 GitHub 只读核对既有发布标签。审计时 **main** 与 **v1.0.0-preprint** 均指向 **21cf67dbc7dbdf93d043efd72ef6bb72cc504037**。三个公开 PDF 的匿名下载均返回 HTTP 200，其逐字节 SHA-256 与 GitHub 附件摘要及本地论文、站点副本和 Zenodo 模板一致。完整记录见 [已发布基线](release/PUBLISHED-BASELINE.json)。
- 本候选只更新发现性材料。三篇论文目录中的 48 个文件逐一与该提交的 Git blob 匹配。既有 Release 的五项附件也与历史摘要匹配。既有标签、Release 记录及附件继续作为版本化引用来源。

## 2. 逐条核对记录

20 条编号条目从论文的标号环境提取并与原文复核，包含 10 条主定理与 10 条辅助结果。其余两条辅助结果是明示的无编号节选或转述。对 22 条分别比对假设、量化范围、结论与引用位置。下表只列核验重点，全量陈述见定理索引。

| 编号 | 论文位置 | 核对的关键语义 |
| --- | --- | --- |
| [P1-T01](THEOREMS.md#p1-t01) | Thm. 1.1, §5 | Integer n ≥ 10,000; prime n < p ≤ n^(5/4); fixed 0 < c < 2^(1/4) for sufficiently large n. Complete splitting is divisibility by X^p−X over the prime field. |
| [P1-T02](THEOREMS.md#p1-t02) | Thm. 1.2, §6 | Integer n ≥ 160,000 in the stated prime range. Counts distinct roots. General deficit uses η ≥ 0, c > 0 and c⁴/2 + ηc² < 1. |
| [P1-T03](THEOREMS.md#p1-t03) | Thm. 1.3, §7 | e ≥ 2 and n = (pᵉ−1)/2. For p ≥ 433, p ≡ 1 mod 4, the root deficit counts roots over the extension. For p ≥ 7, p ≡ 3 mod 4, the conclusion is the stated monomial divisibility over the prime field. |
| [P1-T04](THEOREMS.md#p1-t04) | Thm. 1.4, §3 | n ≥ 2; odd characteristic; distinct nonzero roots over the algebraic closure counted only when their multiplicities are prime to p. |
| [P1-T05](THEOREMS.md#p1-t05) | Thm. 5.2, §5.3 | Integers h ≥ 0 and K ≥ 3, strict n > B_K(h)+100K+200, and prime n < p ≤ U_K(h). Checked N_s, C_s, B_s(h), U_s(h), and n−h−1. |
| [P2-T01](THEOREMS.md#p2-t01) | Thm. 1.1, §6 | Odd prime m ≥ 5. Full symmetric group or unique root pairing with a nonsolvable, doubly transitive induced action. |
| [P2-T02](THEOREMS.md#p2-t02) | Thm. 1.2, §7 | Odd prime m ≥ 5; exact parity group equivalence for absence of every witness. Possible only for m ≡ 5 or 7 mod 8; infinitude for m ≡ 1 or 3 mod 8 gives no bound on the least witness. |
| [P2-T03](THEOREMS.md#p2-t03) | Thm. 1.3, §3 | Even n ≥ 4. Sign and odd unit mod 8, absence of real roots, and the necessary 8 ∣ n for rational square discriminant. |
| [P2-S01](THEOREMS.md#p2-s01) | §2, prose | Unnumbered paragraph. S_j ≡ 2 mod 4 for j ≥ 1; 2-Eisenstein for n ≥ 1; local root-field degree and root valuations. Irreducibility is its Eisenstein consequence. |
| [P2-S02](THEOREMS.md#p2-s02) | Lemma 4.1, §4 | n = rm, r = 2^a ≥ 2, m odd, and m(r−1) > 1. Distinct cluster and same cluster valuations use v₂(2)=1. |
| [P2-S03](THEOREMS.md#p2-s03) | Prop. 4.2, §4 | n = 2m with m > 1 odd; f = ord_m(2); wild inertia and flip trace over the stated finite fields; tame order m and arithmetic Frobenius action. |
| [P2-S04](THEOREMS.md#p2-s04) | Prop. 5.3, §5 | All odd prime m in degree 2m. Exclusion concerns the action on an invariant pairing when one exists. |
| [P2-S05](THEOREMS.md#p2-s05) | Lemma 5.1, §5 | Monic separable polynomial in ℤ[X], exactly one root in the prime field and that root simple. The hypothesis concerns a root in the prime field. |
| [P2-S06](THEOREMS.md#p2-s06) | Lemma 5.2, §5 | Prime m ≥ 7 and each odd prime p. At least three distinct nonzero roots in the algebraic closure, each of multiplicity at most two. |
| [P3-T01](THEOREMS.md#p3-t01) | Thm. 1.1, §4 | Fixed odd p for the support bound; p ≡ 3 mod 4 for the irreducibility count; simultaneous window for the same residue class, with the stated exceptional-degree count. |
| [P3-T02](THEOREMS.md#p3-t02) | Thm. 1.2, §§6–7 | Odd prime p, integers e,d ≥ 1; n = q = pᵉ. Extension root bound in 𝔽_(q^d), then total-degree and asymptotic counts for distinct irreducible factors over 𝔽_p. |
| [P3-S01](THEOREMS.md#p3-s01) | Prop. 3.1, §3 | Odd prime p, a = (p−1)/2; E_p as defined. Central coefficient vanishes for p ≡ 3 mod 4 and equals the nonzero binomial expression for p ≡ 1 mod 4. |
| [P3-S02](THEOREMS.md#p3-s02) | §5, equations (1)–(2) | Unnumbered extract. Odd p, q = pᵉ and e ≥ 1. Polynomial identity over the prime field; the projection and its fibers over the algebraic closure, with v ≠ 0 and the singleton branch case included. |
| [P3-S03](THEOREMS.md#p3-s03) | Lemma 6.1, §6 | d ≥ 1; odd characteristic; each ordinary and twisted scheme in (ℙ¹)^d is zero-dimensional and satisfies the geometric point bound. |
| [P3-S04](THEOREMS.md#p3-s04) | Prop. 8.1, §8 | The two maps from the smooth projective normalization have different branch loci in every odd characteristic. The specified composition cannot hold for a nonconstant self-map. |
| [P3-S05](THEOREMS.md#p3-s05) | Prop. 8.2, §8 | Fixed coefficient field, fractional-linear A, Frobenius equation on ℙ¹ and finite projection value; degree at most es times the projective linear group order. |
| [P3-S06](THEOREMS.md#p3-s06) | Prop. 8.3, §8 | Fixed odd prime and offset parameters, strict bound on q₀ and subsequent pᵉ, seed irreducible factor over 𝔽_p and period modulo 2d. It becomes proper when the new degree exceeds d. |

### 修正与三种格式

- 保留全部 22 个稳定编号。对 P1-T05、P2-S04、P3-S03 至 P3-S06 补足索引读者所需语境。P2-S01、P3-S02 明示为无编号转述。P2-T02 补充不带最小见证上界和候选群未证实际出现的说明。正式数学陈述字节层面的变换限于宏展开与显示格式。
- 将证明链接优先定位到实际证明标题或开头。P2-T02 同时定位论证所在小节和结论证明。JSON 的版本化文件链接基址使用 GitHub 的文件视图。对正文中的条件和结论保留原论文的变量、量词和记号约定。
- Markdown、LaTeX、JSON 生成及独立条目比对均通过。相同编号、陈述、语境、证明定位及状态可相互核对。二十条有原编号的条目还与 PDF 的印刷定理编号交叉核验。LaTeX 总表独立编译为 6 页，未出现超宽或未定义引用。 [Markdown](THEOREMS.md) · [LaTeX](THEOREMS.tex) · [JSON](docs/theorems.json)
- 所有条目标为预印本含纸笔论证与本地审计。完整形式化及外部同行评审待完成，索引没有把局部 Lean 结果、有限计算证书或目录一致性当作独立数学核验。 [AI 代理导读](AGENTS.md) · [形式化范围](FORMALIZATION.md)

## 3. 链接、站点与引用

- 已核对 510 处 Markdown 相对、锚点及固定版本源码链接，以及五个静态 HTML 页的链接和 sitemap。带仓库前缀的本地模拟通过 10 项 HTTP 与 MIME 类型检查。已有 GitHub Release 下载和计划中的 Pages 下载分别验证，计划的真实 Pages 地址在审计中返回 404。
- 每篇有独立 HTML 标题、可见摘要、标准引用标题和日期标签、计划的同站 PDF URL、结构化数据及一条版本化 BibTeX。预览不要求脚本、登录或弹窗。确认作者前有意省略机器可读署名与 DOI，历史 PDF 保留作者占位。生产站点的抓取头、robots 策略、实际收录均需在授权部署后另核。不能保证 Google Scholar 或任何 AI 系统收录。 [静态首页](docs/index.html) · [收录指南](https://scholar.google.com/intl/en/scholar/inclusion.html)
- 已准备三个互相独立的 Zenodo 元数据草案。每份与指定预印本和固定 PDF 一一对应，包含版本、关键词、摘要、公开版本日期、旧发布链接及摘要值。未创建 Zenodo 记录，未预留或注册 DOI。 [Zenodo 操作及引用](metadata/zenodo/README.md) · [当前 BibTeX](CITATIONS.bib)

## 4. 最终状态与授权

OEIS A006318 原猜想仍开放。三篇预印本尚未经外部同行评审，完整主定理尚未全部形式化，DOI 尚未注册。作者姓名、署名顺序、公开联系方式、机构或独立研究者标识、许可与公开范围仍须确认。本轮未执行 GitHub push、Pages 启用、Zenodo 上传、发布或 DOI 注册。 [最终确认清单](release/USER-CONFIRMATIONS.md) · [GitHub 更新和 Pages 操作](GITHUB-UPDATE-CHECKLIST.md)

复验命令在包根目录运行。

    python -B tools/verify_discoverability.py
    python -B tools/audit_final_release.py --http
    python -B computation/tests/verify.py
