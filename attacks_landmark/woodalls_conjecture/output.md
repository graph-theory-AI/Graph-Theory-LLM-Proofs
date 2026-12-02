```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I obtain three disjoint dijoins whenever the minimum dicut size is at least 12, and remove the prime-power restriction from Mészáros’s partition-connectivity case of Woodall’s conjecture.",
  "would_publish": false,
  "caveats": "The general conjecture, including minimum dicut size 3, remains open. The improvements are deductions from Jafari’s November 2026 preprint, not independent proofs of its orientation theorems.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Gérard Cornuéjols, Siyue Liu, R. Ravi, Approximately Packing Dijoins via Nowhere-Zero Flows, arXiv:2311.04337, DOI 10.1007/s00493-025-00159-x",
    "Gérard Cornuéjols, Siyue Liu, R. Ravi, A Min–Max Relation on Dicuts and Dijoins in Weighted Chordal Digraphs, DOI 10.1002/jgt.70076",
    "Michael Floros, Packing Dijoins in 5-Chordal Digraphs: A Weighted Min–Max Theorem and a Strongly Polynomial Algorithm, version 3, DOI 10.5281/zenodo.24573359",
    "Ahmad Abdi, Gérard Cornuéjols, Daniel Dadush, Mahsa Dalirrooyfard, Lower bounds for cube-ideal set-systems, arXiv:2505.14497, DOI 10.1112/plms.70199",
    "András Mészáros, A note on disjoint dijoins, DOI 10.1007/s00493-018-3862-6",
    "Amir Jafari, The Modular Nash–Williams Theorem, arXiv:2610.07034v4, Theorems 9 and 20"
  ],
  "new_relative_to": "Cornuéjols–Liu–Ravi’s general floor(k/6) bound improves to floor(k/6)+1 for k at least 2; Mészáros’s exact result under (k−1,1)-partition-connectivity extends from prime powers to every k, with a weaker connectivity condition when the vertex imbalances have a common divisor with k."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no proof or counterexample for unrestricted finite digraphs**. I searched for “Woodall”, “dicut”, and “packing dijoins”, searched for papers citing the Cornuéjols–Liu–Ravi results, and checked the OpenAI mathematics release overview for “Woodall” and “dijoin”. The June 2026 chordal-graph paper still identifies the unweighted conjecture as open. ([onlinelibrary.wiley.com](https://onlinelibrary.wiley.com/doi/full/10.1002/jgt.70076))

There is a post-review advance: Michael Floros’s November 26 preprint reports the **weighted** min–max theorem for graphs with no induced cycle of length at least six, extending the chordal result. The author reports a Lean formalization and extensive AI assistance; I checked the author’s release record, not the Lean build. The restriction to 5-chordal graphs is part of the theorem. Another result, published in August but already on arXiv in 2025, is Abdi–Cornuéjols–Dadush–Dalirrooyfard’s Theorem 1.9: in the sink-regular bipartite setting there are exponentially many minimal dijoins meeting every minimum dicut exactly once. It does not assert that these dijoins can be chosen disjointly. ([zenodo.org](https://zenodo.org/records/24573359))

**Correction to the supplied review:** Cornuéjols–Liu–Ravi’s Theorem 1 states \(\lfloor k/6\rfloor\). It gives three dijoins at \(k\ge18\), **not** at \(k\ge3\). The new input for the attack below is Amir Jafari’s November 4 preprint on modular orientations and circular flows, which credits ChatGPT assistance. I did not find the two dijoin consequences below stated in the sources searched. ([link.springer.com](https://link.springer.com/article/10.1007/s00493-025-00159-x))

## Phase 2 — Two packing consequences

Write \(D=(V,A)\), let \(G\) be its underlying multigraph, and let \(\nu(D)\) be the maximum number of disjoint dijoins. We may ignore loops and work in a weakly connected component: for the convention of nonempty dicuts, componentwise packings combine by taking unions of corresponding color classes.

### 1. A general bound: \(\nu(D)\ge \max\{2,\lfloor k/6\rfloor+1\}\) for \(k\ge2\)

There are two ingredients. The first is that a finite connected bridgeless graph has a circular \(r\)-flow for some **strictly** smaller \(r\) than six. Here is how to obtain precisely the strictness needed from the current version of Jafari’s paper. Define the fractional spanning-tree packing number by its partition formula
\[
s(G)=\min_{\mathcal P:\,|\mathcal P|\ge2}
\frac{e_G(\mathcal P)}{|\mathcal P|-1},
\]
where \(e_G(\mathcal P)\) counts edges between different parts. If \(G\) is 3-edge-connected, a partition into \(p\) parts has at least \(3p/2\) crossing edges. Thus \(s(G)>3/2\), by finiteness. Jafari’s Theorem 20 gives circular flow number at most \(2+2/(s(G)-1)<6\). ([arxiv.org](https://arxiv.org/html/2610.07034v4))

For the bridgeless case, contract one edge \(e\) of a two-edge cut \(\{e,f\}\). A circular flow on the contraction lifts: conservation determines the current on the restored \(e\), and summing conservation over one original shore gives \(|f_e|=|f_f|\). Loops created by contraction can first be restored with magnitude one. Contraction creates no bridge, so iteration ends at a 3-edge-connected graph or a single vertex. This also explains why no uniform positive gap below six is needed. ([arxiv.org](https://arxiv.org/html/2610.07034v1))

Now suppose \(D\) has minimum dicut size \(k\ge2\). Its underlying graph is bridgeless, since a bridge alone is a dicut. Orient a circular \(r\)-flow positively, with \(r<6\). Color an arc of \(D\) red if it agrees with this orientation and blue otherwise. On a dicut \(C\), the total flow in the two directions is equal, and each magnitude is between \(1\) and \(r-1\). Consequently
\[
\min\{|C_{\rm red}|,|C_{\rm blue}|\}
\ \ge\ \frac{|C|}{r}
\ >\ \frac{k}{6}.
\]
Both counts are therefore at least \(t=\lfloor k/6\rfloor+1\). This is where rounding matters. Even the ordinary six-flow theorem gives \(\lceil k/6\rceil\) by this argument; strictness gives the extra unit **also when \(6\mid k\)**. ([link.springer.com](https://link.springer.com/article/10.1007/s00493-025-00159-x))

For completeness, pass from the two color classes to \(t\) disjoint dijoins by the Cornuéjols–Liu–Ravi branching argument. In a red auxiliary digraph put \(t\) forward copies of every original arc and one reverse copy of each red arc. Make a separate blue auxiliary digraph the same way. Every nonempty proper vertex set has at least \(t\) entering arcs in each auxiliary digraph: either an original arc enters it, or its outgoing dicut supplies \(t\) reverse copies of the relevant color. ([link.springer.com](https://link.springer.com/article/10.1007/s00493-025-00159-x))

Fix a root. By Edmonds’s theorem, pack \(t\) disjoint spanning out-arborescences in the red auxiliary digraph and \(t\) disjoint spanning in-arborescences in the blue one. Pair them arbitrarily. Each pair is strongly connected, so it uses a reverse copy across every original dicut. Take as its dijoin the original arcs whose reverse copies it uses. These dijoins are disjoint: each reverse copy exists on only one side and is used by at most one arborescence there. The red and blue sets themselves also give two dijoins. This proves the bound, and in particular **\(k=12\) suffices for three**. The improvement is additive; the asymptotic constant is still \(1/6\). ([link.springer.com](https://link.springer.com/article/10.1007/s00493-025-00159-x))

### 2. An exact case for every \(k\), not just prime powers

For \(F\subseteq A\), write \(\partial F(v)=d_F^+(v)-d_F^-(v)\), and put
\[
g=\gcd\bigl(k,\{\partial A(v):v\in V\}\bigr).
\]

**Theorem.** Suppose \(k\ge2\) is the minimum dicut size. If
\[
\boxed{\quad s(G)>k-g,\quad}
\]
then \(A\) can be partitioned into \(k\) dijoins. In fact, reversing any one class makes \(D\) strongly connected.

In particular, \(s(G)>k-1\) suffices with **no arithmetic restriction on \(k\)**. This is exactly the partition-connectivity hypothesis in Mészáros’s theorem, which required \(k\) to be a prime power. For example, at \(k=6\) the sufficient threshold is \(s(G)>5\) without degree assumptions, or \(s(G)>3\) if every vertex imbalance is divisible by three. ([egres.elte.hu](https://egres.elte.hu/qp/egresqp-15-05.pdf))

**Proof.** We use the following equal-splitting fact. If \(h\mid\partial F(v)\) for every \(v\), then \(F\) partitions into \(h\) sets with identical boundary vector \(\partial F/h\). Indeed, for the node–arc incidence matrix \(B_F\), with positive sign at the tail, the system
\[
0\le x\le1,\qquad B_Fx=\partial F/h
\]
contains \(x=\mathbf1/h\). Total unimodularity gives a \(0,1\) solution. Remove its support and repeat with \(h-1\). This is the incidence-matrix splitting used by Mészáros. ([egres.elte.hu](https://egres.elte.hu/qp/egresqp-15-05.pdf))

Write \(D^F\) for the orientation obtained by reversing \(F\). If \(F_i\) is one of the \(h\) equal-boundary pieces, then for every shore \(U\),
\[
d^+_{D^{F_i}}(U)
=\left(1-\frac1h\right)d^+_D(U)+\frac1h d^+_{D^F}(U).
\]
Thus if \(D^F\) is strongly connected, so is \(D^{F_i}\): the right side is positive on every nontrivial shore. If \(g=k\), simply split \(A\) into \(k\) equal-boundary pieces. In that case \(D^A\) is the reverse of \(D\), and the displayed expression is again positive because \(G\) is connected and \(k\ge2\).

Otherwise put \(q=k-g>0\). By Jafari’s Theorem 9, since \(s(G)>q\), there is a **strongly connected** orientation \(O\) with
\[
d_O^+(v)\equiv d_D^+(v)\pmod q
\qquad(v\in V).
\]
The prescription is compatible because the sum of the prescribed outdegrees is \(|A|\) modulo \(q\). ([arxiv.org](https://arxiv.org/html/2610.07034v4))

Let \(F\) consist of the arcs reversed in going from \(D\) to \(O\). Then
\[
\partial F(v)=d_D^+(v)-d_O^+(v)\equiv0\pmod q.
\]
Split \(F\) into \(q\) equal-boundary pieces. Reversing any one makes \(D\) strongly connected, since \(D^F=O\).

The complement supplies the remaining **\(g\)** classes. Indeed, \(g\mid q\) and \(g\mid\partial A(v)\), so \(g\mid\partial(A\setminus F)(v)\) at every vertex. Reversing \(A\setminus F\) gives the reverse of \(O\), also strongly connected. Split \(A\setminus F\) into \(g\) equal-boundary pieces and apply the same identity. We now have \(q+g=k\) classes. Each must meet every original dicut, since reversing a class that missed a dicut would leave that cut directed. \(\square\)

**Why this does not settle \(k=3\).** Orient \(K_{3,4}\) from its part of size three to its part of size four. Its minimum dicut has size three. The modular construction would seek an even-boundary dijoin \(F\) whose complement is also a dijoin. Both must meet every vertex star, so \(F\) would have degree exactly two at every vertex. That counts six edges at the sources but eight at the sinks, an impossibility. Yet the graph does pack three dijoins: label the parts starting at zero and color \(ij\) by \(i+j\bmod 3\); every star sees every color, and every dicut contains a star. Thus the obstruction is to the **equal-boundary construction**, not to Woodall’s conjecture.