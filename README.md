# PC-90318 · Degree at least 16 and order at least 53

**Update:** The [14-page supplement](bounds/proof.pdf) strengthens the original 49-vertex bound to **53**, or **65** in degree 20. [Guide and checks](bounds/README.md). The first paper below supplies the degree bound, the structural reductions and the finite certificate.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources.

[22-page paper](proof.pdf) · [Theorem](result.md) · [Outputs](check_output.txt) · [Proof audit](audit.md) · [Research record](log.md) · [Timed excerpts](trace.jsonl)

A partial solution to [Majid's Conjecture 4.7](https://arxiv.org/pdf/2611.39915v1#page=15), after [proposal #3002](https://github.com/OpenRSI-Foundation/physics-commons/issues/3002). We exclude degree twelve at arbitrary order. An argument with parity cuts then yields the vertex bound. The orthogonal-matrix description of the complementary case and the minimal-edge result apply at all even degrees at least four. No enumeration of graphs up to order 48 is needed. Existence at larger orders remains undecided here.

## Short proof check

From this directory, with Python 3.10 or later (tested with 3.12.3). Only the standard library is required. Use assertions enabled.

~~~sh
python3 -B mass.py
python3 -B complete.py
python3 -B small.py
python3 -B damage.py
~~~

[The data](bases.txt) are not trusted. [mass.py](mass.py) verifies each orbit and their total, and [complete.py](complete.py) checks all completions. [small.py](small.py) includes degrees four and eight, and [damage.py](damage.py) checks rejection of corrupt inputs.

## Optional independent checks

~~~sh
g++ -O2 -std=c++17 singles.cpp -o singles
./singles < bases.txt | python3 -B cross.py
python3 -B controls.py
python3 -B cuts.py
~~~

The [C++ search](singles.cpp) chooses one set at a time. The [comparison](cross.py) checks the entire list against Python. [Whole graph tests](controls.py) and [parity-cut tests](cuts.py) include real examples and the first program also tests a nonflat perturbation. To regenerate the certificate with the optional pynauty 2.8.8.1, run:

~~~sh
python3 -B propose.py | cmp - bases.txt
~~~

See the [sources](sources.md) for the use of earlier work. Optional PDF rebuild: python3 -IB render.py with Pandoc, pdfLaTeX and the packages in layout.tex. Tools: OpenAI Codex (gpt-6.3-astra xhigh), Python, pynauty, C++17, GCC, GitHub CLI, arXiv, DataCite, Ruff, clang-format, Pandoc, pdfLaTeX and Poppler. Original text and data CC BY 4.0; code Apache-2.0.
