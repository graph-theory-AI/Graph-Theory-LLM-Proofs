```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For every d ≥ 2 there is a digraph of constant outdegree 3(d−1) with no (d,d)-split; moreover, if f(2) is finite, then f(d) is eventually exactly affine with integer slope at least 3.",
  "would_publish": true,
  "caveats": "The lower bound is unconditional, but the eventual affine formula is conditional; neither settles whether f(2) is finite.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Noga Alon, Splitting digraphs, DOI 10.1017/S0963548306008042",
    "Micha Christoph, Kalina Petrova, Raphael Steiner, A note on digraph splitting, arXiv:2310.08449, DOI 10.1017/S0963548325000045",
    "Raphael Steiner, Subdigraphs of prescribed size and out-degree, arXiv:2210.12699, DOI 10.1002/jgt.23016",
    "Noga Alon, Jørgen Bang-Jensen, Stéphane Bessy, Out-colourings of digraphs, arXiv:1706.06441",
    "Bin Chen, Lanchao Wang, Prescribed-order subdigraphs with large minimum out-degree, arXiv:2608.09728",
    "Sandra Albrechtsen, Raphael Steiner, Proof of Lichiardopol's conjecture on disjoint directed cycles of distinct lengths, arXiv:2608.20012"
  ],
  "new_relative_to": "A degree-transfer inequality strengthens Christoph–Petrova–Steiner's conditional linear-order bound to eventual exact affine growth on the diagonal. It also amplifies the excess over 2d from the tournament obstructions of Steiner and Chen–Wang into the unconditional bound f(d) ≥ 3d−2 for unrestricted digraphs."
}
```

## Phase 1 — Status

**As of November 30, 2026, I found no resolution of the finiteness question.** I use Alon’s intended formulation: \(f(d)=F(d,d)\) is the least **ambient** minimum outdegree forcing a partition into two nonempty parts each of induced minimum outdegree at least \(d\), or \(\infty\) if there is no such threshold. The Garden statement has \(d\) where the ambient hypothesis should read \(f(d)\). Digraphs are finite, loopless, and without parallel arcs. ([openproblemgarden.org](https://www.openproblemgarden.org/op/splitting_a_digraph_with_minimum_outdegree_constraints))

Christoph–Petrova–Steiner, Theorem 2, prove that \(f(2)<\infty\) implies \(F(s,t)=\Theta(s+t)\), with explicit upper bound \((e^2/3)f(2)^6\max\{s,t\}\). A paper citing that result **after** the supplied review is Albrechtsen–Steiner, submitted August 20, 2026: its introduction explicitly distinguishes the still-open splitting problem from the cycle-packing conjecture it solves. I searched for the problem by title, by \(F(2,2)\), and by “two vertex-disjoint subdigraphs” with minimum outdegree, including date-filtered and language-model-credit searches; I also checked the OpenAI mathematics manuscript index. ([cambridge.org](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/note-on-digraph-splitting/B377DD1BD9779DFFEE6DA45A43458ACD))

**The relevant quantitative advance** is Chen–Wang, submitted August 10, 2026. Their Lemma 3.4 improves the obstruction for a prescribed-order subtournament from a logarithmic to a square-root deficit. This is not itself a theorem about both classes of a partition. The first step below transfers it to that setting; the main new step then passes from tournaments to unrestricted digraphs. ([arxiv.org](https://arxiv.org/abs/2608.09728))

## Phase 2 — A degree-transfer inequality

Call a partition into two nonempty parts of induced minimum outdegree at least \(r\) an **\(r\)-split**. The key result is the following inequality: whenever \(t\ge r\ge2\) and \(f(r)<\infty\),
\[
\boxed{\displaystyle
 f(t)\le f(r)+
 \left\lfloor\frac{f(r)-1}{r-1}\right\rfloor(t-r).
}
\tag{1}
\]
The floor matters: it yields both an unconditional lower bound and an eventual exact formula.

### The tournament obstruction used as input

For some \(\gamma>0\) and every sufficiently large \(n\), there is a regular tournament \(T\) on \(2n+1\) vertices such that every \(n\)-set \(X\) satisfies
\[
\delta^+(T[X])<\frac{n-1}{2}-\gamma\sqrt n.
\tag{2}
\]
Indeed, Chen–Wang’s Lemma 3.4 with \(\alpha=2\) bounds the probability of failure for a fixed \(X\) by \(n(C_2\gamma)^n\). There are at most \(2\cdot4^n\) choices of \(X\), so take \(4C_2\gamma<1\). ([arxiv.org](https://arxiv.org/html/2608.09728v1))

The useful observation is that **(2) then holds for every nonempty set of size at most \(n\)**. In a regular tournament, the number of arcs from \(\overline X\) into \(X\) is
\[
n|X|-\binom{|X|}{2}=\frac{|X||\overline X|}{2}.
\]
Thus some outside vertex has at least \(|X|/2\) outneighbors in \(X\), whereas \(\delta^+(T[X])\le (|X|-1)/2\). Adding that vertex does not decrease the induced minimum outdegree. Iterate to reach size \(n\).

In particular, taking \(n=2t+\lfloor\gamma\sqrt t\rfloor\), for every sufficiently large \(t\) we obtain a tournament of outdegree \(n\) with **no \(t\)-split**: the smaller part would contradict (2). Combined with Alon–Bang-Jensen–Bessy, Theorem 7.1(1), this gives \(2t+\Theta(\sqrt t)\) for the tournament-only splitting threshold. The construction below gives a larger obstruction once the host need not be a tournament. ([arxiv.org](https://arxiv.org/html/2608.09728v1))

### Proof of the transfer inequality

We prove a statement that does not assume any threshold is finite. Let \(k\ge r\ge2\), \(t\ge r\), and put
\[
q=\left\lfloor\frac{k-1}{r-1}\right\rfloor,\qquad
M=k+q(t-r).
\]
**Given any digraph \(D\) with \(\delta^+(D)\ge M\), one can construct a digraph \(H\) of constant outdegree \(k\) such that every \(r\)-split of \(H\) restricts to a \(t\)-split of \(D\).**

The construction replaces the outgoing arcs of each original vertex by a finite acyclic gadget. Its purpose is to ensure that if the root belongs to a class of minimum outdegree \(r\), at least \(t\) of its original outneighbors belong to that class.

Fix a set \(U\) of \(M\) terminals. For any family \(\mathcal B\subseteq\binom{U}{t-1}\), we construct a gadget with a root, terminal sinks \(U\), and exactly \(k\) distinct outneighbors at each nonterminal. We require the following property:

> If \(W\) is a set of gadget vertices such that every nonterminal in \(W\) has at least \(r\) outneighbors in \(W\), and \(W\cap U\subseteq S\) for some \(S\in\mathcal B\), then the root is not in \(W\).

Thus each \(S\) is one possible terminal set that must not support the root. Induct on \(|\mathcal B|\).

* **If \(|\mathcal B|\le q\):** From each \(S\in\mathcal B\), mark \(t-r\) elements. At most \(q(t-r)\) terminals are marked, leaving at least \(k\) unmarked. Give the root arcs to any \(k\) distinct unmarked terminals. At most \(r-1\) of them belong to any one \(S\), proving the property.
* **If \(|\mathcal B|>q\):** Give the root \(k\) distinct children. Assign to each child a label \(S\in\mathcal B\), using each label at most \(r-1\) times. This is possible because \(|\mathcal B|(r-1)\ge k\). A child labelled \(S\) is the root of a fresh gadget for \(\mathcal B\setminus\{S\}\); these gadgets share their terminals \(U\) but no nonterminals. If \(W\cap U\subseteq S_0\in\mathcal B\), induction excludes from \(W\) every child whose label is not \(S_0\). At most \(r-1\) children remain available, so the root cannot belong to \(W\).

This proves the property by finite induction. In particular, using **all** \((t-1)\)-subsets as \(\mathcal B\), membership of the root in \(W\) forces \(|W\cap U|\ge t\).

Now choose \(M\) distinct original outneighbors \(U_v\) for each \(v\in V(D)\). Delete the original arcs and insert the full-family gadget rooted at \(v\) with terminals \(U_v\), using fresh auxiliary vertices for each gadget. The resulting \(H\) is loopless and has exactly \(k\) distinct outneighbors per vertex.

Let \(W\) be either part of an \(r\)-split of \(H\). It contains a directed cycle, and every directed cycle of \(H\) meets \(V(D)\), since deleting the original vertices leaves only acyclic gadget interiors. Thus \(W\cap V(D)\ne\varnothing\). For each \(v\) in this intersection, the gadget property gives \(|W\cap U_v|\ge t\). These are original outneighbors of \(v\), so
\[
\delta^+\bigl(D[W\cap V(D)]\bigr)\ge t.
\]
This proves the stated restriction property for both parts. Taking \(k=f(r)\) proves (1).

### Unconditional consequence: \(f(d)\ge 3d-2\)

Fix \(d\ge2\). In the construction take \(r=d\) and \(k=3(d-1)\). Then **\(q=2\)**, so the ambient degree needed for the input graph is only
\[
M=3(d-1)+2(t-d)=2t+d-3.
\]
Choose \(t\ge d\) large enough that the tournament obstruction above has outdegree at least \(2t+d-3\). It has no \(t\)-split. Its replacement \(H\) therefore has no \(d\)-split, despite having constant outdegree \(3(d-1)\). Hence
\[
\boxed{f(d)\ge 3d-2\qquad(d\ge2).}
\]

This conclusion does not depend on the unrefereed 2026 estimate. For a deterministic input one can instead use Steiner’s explicit tournaments from Theorem 2 of arXiv:2210.12699: with \(n=(3^h-1)/2\), their outdegree is \(n\) and every nonempty set of size at most \(n\) has minimum outdegree at most \((n-h)/2\). Taking \(t=\lfloor(n-h)/2\rfloor+1\) gives \(n-2t\ge h-2\), which is all the replacement needs. ([arxiv.org](https://arxiv.org/pdf/2210.12699))

### Conditional consequence: eventual exact affine growth

Suppose \(f(2)<\infty\). First, (1) gives the explicit bound
\[
f(t)\le 1+(f(2)-1)(t-1)\qquad(t\ge2).
\]
Now set \(a_r=(f(r)-1)/(r-1)\). Taking \(t=r+1\) in (1) gives
\[
f(r+1)-1\le f(r)-1+\lfloor a_r\rfloor\le r a_r.
\]
Hence \(a_{r+1}\le a_r\). The integers \(\lfloor a_r\rfloor\) eventually stabilize at some \(m\), and the unconditional lower bound gives \(m\ge3\). From that point on,
\[
b_r=f(r)-1-m(r-1)
\]
is a nonnegative integer satisfying \(b_{r+1}\le b_r\), again by (1). It too eventually stabilizes. Consequently there are integers \(m\ge3\) and \(b\ge0\) such that
\[
\boxed{f(d)=m(d-1)+b+1\quad\text{for all sufficiently large }d.}
\]

What remains unresolved is precisely finiteness at \(d=2\). The counterexamples above raise the necessary ambient degree as \(d\) grows; they do not give unbounded ambient degree at any **fixed** \(d\).