# PC-90318 · Parity cuts and the 53-vertex bound

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers with equal contributions (50% each): supervision and computing resources.

[14-page supplement](proof.pdf) · [Theorem](result.md) · [Verification notes](audit.md) · [Outputs](check_output.txt) · [Research record](log.md) · [Timed excerpts](trace.jsonl)

This is a partial solution to [PC-90318](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90318), [Majid's Conjecture 4.7](https://arxiv.org/abs/2611.39915v1). Our [first paper](https://github.com/DelicateNorman/pc-90318/blob/9bae3ac8c902dddfd53f0968be74f7cacfa4043f/proof.pdf) excludes degrees below 16 using a finite certificate and proves order at least 49. This supplement strengthens the order bound to **53** (to **65** in degree 20). It does not prove existence at those orders. We use the block framework of [the Lean project](https://doi.org/10.5281/zenodo.24733435) via the rederivations in that first paper.

## Checking the proof

Start with the [degree certificate and instructions](../README.md) in the parent directory. For the stronger order bound one needs only pp. 2–9, 15–17 and the small-block classification on p. 20 of the first paper once the degree bound has been established. In particular the equality-case analysis for 49 is not needed.

1. [Data](setup.md), [width congruence](width.md), [projections](projection.md), [witness events](events.md).
2. [Tight hyperplane](hyperplane.md), [rank on the other half](rank.md), [normal planes](intersect.md).
3. [Quadratic parity](slices.md), [integer moments](moment.md), [column count](count.md).
4. [Five-label block](five.md), [order bound](final.md).

The extension has no computational prerequisite beyond the degree exclusion. To run the optional diagnostics here with Python 3.10+ (tested on 3.12.3), enable assertions and use:

~~~sh
python3 -IB planes.py
python3 -IB orthogonal.py
python3 -IB graphs.py
~~~

The [plane test](planes.py) checks all possible locations and absence of an extra unit in one four-dimensional slice. The [orthogonal test](orthogonal.py) groups side partitions by the sum of two ranks. The [graph test](graphs.py) uses the parent directory's graph constructors and basis data. Its output gives degree, block count, exterior count, Boolean degree of the parity of H (−1 for zero), and frequencies of H over cuts modulo complementation. Even-order examples only test identities valid without odd order. None of these scripts decides the conjecture.

To rebuild the PDF, run python3 -IB render.py from this directory with Pandoc, pdfLaTeX and the packages in [the shared layout](../layout.tex). [Rendering script](render.py). Tools for this extension: OpenAI Codex (gpt-6.3-astra xhigh), Python, Ruff, GitHub CLI, Pandoc, pdfLaTeX and Poppler. Original text and data CC BY 4.0; code Apache-2.0.
