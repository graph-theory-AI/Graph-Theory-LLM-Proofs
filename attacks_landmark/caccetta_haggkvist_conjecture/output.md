```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I prove the full cycle-length bound for digraphs admitting an abelian automorphism group with two vertex orbits, and the triangle bound for digraphs admitting a two-cell in/out-equitable partition.",
  "would_publish": true,
  "caveats": "Neither result covers arbitrary digraphs. I did not find these extensions in the literature searched; that is not an exhaustive priority determination.",
  "status_check": "partially_advanced",
  "status_sources": [
    "OpenAI, A proof of Seymour’s second-neighborhood conjecture, OpenAI math release family 173, manuscript dated September 23, 2026, Theorem 1.1 and Corollaries 5.1 and 6.1.",
    "Romain Bourneuf, Pierre Charbit, Samuel Coulomb, Stéphan Thomassé, A short proof of Seymour’s Second Neighborhood Conjecture, arXiv:2611.32872v1.",
    "Andrzej Grzesik, Justyna Jaworska, Piotr Kuc, Minimum outdegree forcing directed cycles, arXiv:2611.22909v1.",
    "Josh P. (Codex-generated manuscript), Fixed outdegree six in the Caccetta-Haggkvist conjecture, v0.2.0, DOI listed by the authors: 10.5281/zenodo.21495432.",
    "Jan Hladký, Daniel Král’, Sergey Norin, Counting flags in triangle-free digraphs, arXiv:0908.2791v4."
  ],
  "new_relative_to": "Hamidoune’s vertex-transitive theorem, stated and proved in Nathanson, arXiv:math/0603469, Theorem 8, covers one vertex orbit. The all-length result below permits two orbits of an abelian group, of unequal sizes and without regularity. For triangles, OpenAI’s Corollary 6.1 assumes both minimum degrees; the equitable-partition result below needs only the outdegree bound."
}
```

## Phase 1 — Status as of November 30, 2026

**The full conjecture remains open.** It dates to 1978, not 2013. Grzesik, Jaworska and Kuc state it as Conjecture 1.1 in their November 17, 2026 preprint. Their Theorems 1.4–1.5 determine thresholds for a cycle of **exactly** a prescribed sufficiently large length; those thresholds are not the \(n/\ell\) threshold for a cycle of length **at most** \(\ell\). An older full-proof claim by Mehendale is not a resolution: for example, the arc-count bound on page 22 of that manuscript would give at most \(n(n-1)/3\) arcs in a directed-triangle-free oriented graph, contradicted by a transitive tournament. ([arxiv.org](https://arxiv.org/abs/2611.22909))

There are two relevant developments since the May 8 review:

- **The semidegree triangle case is proved.** OpenAI’s Corollary 6.1 gives a directed triangle when both minimum degrees are at least \(n/3\) in an oriented graph. The underlying second-neighborhood theorem has a Lean formalization, and Bourneuf, Charbit, Coulomb and Thomassé posted a short alternative proof on November 24. For outdegree alone, Hladký–Král’–Norin’s Theorem 1.2 proves the \(0.3465n\) bound; their §5.2 reports a \(0.3388n\) improvement by de Joannis de Verclos, Sereni and Volec. Neither reaches \(n/3\). ([github.com](https://github.com/openai/math/tree/main/preprints/A-proof-of-Seymours-second-neighborhood-conjecture-September-23-2026))
- **There is a separate fixed-\(r=6\) proof claim.** The July 22 Codex-generated release by Josh P. gives a computer-assisted argument for every \(n\) at \(r=6\), with proof certificates. The release is explicitly unrefereed. I inspected the manuscript and its description of the certificates, but did not replay them; nothing below uses this claim. ([github.com](https://github.com/joshp123/solve-a-maths-problem-dont-care-which-make-no-mistakes/blob/main/paper/manuscript.md))

I searched the conjecture under both spellings, recent arXiv work on minimum outdegree and rainbow cycles, references to the triangle and second-neighborhood papers, and AI-produced manuscripts. For the partial results below I also searched *equitable partition*, *two orbits*, *bi-Cayley*, *semi-Cayley*, and *bicirculant*. The comparison result I found for the all-length argument is Hamidoune’s theorem for vertex-transitive digraphs. ([arxiv.org](https://arxiv.org/abs/math/0603469))

## Phase 2 — Two partial results

It is useful to prove the following positive vertex-weighted implication, where \(w(S)=\sum_{v\in S}w(v)\):
\[
 w(N^+(v))\ \ge\ \frac{w(V)}k\quad\text{for every }v
 \qquad\Longrightarrow\qquad
 \text{there is a directed cycle of length at most }k. \tag{1}
\]
Unit weights and \(k=\lceil n/r\rceil\) give the requested statement. Positive integer weights also give the result for arbitrary nonuniform independent blow-ups: use the size of each clone class as its weight, and lift a base cycle by choosing one clone per vertex. We may take \(k\ge2\), since the hypothesis for \(k=1\) is impossible in a loopless digraph. A digon already gives the conclusion.

### 1. The triangle case with two equitable cells

**Theorem 1.** Suppose \(V\) has a partition into two nonempty cells such that, for each ordered pair of cells \(V_i,V_j\), all vertices in \(V_i\) have the same number of out-neighbors in \(V_j\) and the same number of in-neighbors in \(V_j\). Then (1) holds for \(k=3\). No lower bound on the minimum indegree is needed.

**Proof.** Suppose there is neither a digon nor a directed triangle. For every positive weighting \(u\), there exists a vertex \(v\) such that
\[
 2u(N^+(v))+u(N^-(v))<u(V). \tag{2}
\]
Indeed, the weighted second-neighborhood theorem gives \(v\) with \(u(N^{++}(v))\ge u(N^+(v))\). Here \(N^{++}\) is the exact distance-two neighborhood. The three neighborhoods \(N^+,N^-,N^{++}\) are disjoint and exclude \(v\), giving the strict inequality. This uses OpenAI’s Corollary 5.1(i). ([github.com](https://github.com/openai/math/tree/main/preprints/A-proof-of-Seymours-second-neighborhood-conjecture-September-23-2026))

Write \(n_i=|V_i|\), and let \(p_{ij}\) be the outdegree from a vertex of \(V_i\) into \(V_j\), divided by \(n_j\). By equitability and double counting, the indegree of a vertex of \(V_i\) from \(V_j\) is \(n_jp_{ji}\). Applying (2) with unit weights inside each induced cell gives \(p_{ii}<1/3\), since each cell is internally regular.

Let \(m_i=w(V_i)>0\). Averaging the hypothesis of (1) over the vertices of each cell gives
\[
 p_{i1}m_1+p_{i2}m_2\ge (m_1+m_2)/3.
\]
Set
\[
 a=\tfrac13-p_{11},\quad d=\tfrac13-p_{22},\qquad
 b=p_{12}-\tfrac13,\quad c=p_{21}-\tfrac13.
\]
Thus \(bm_2\ge am_1\) and \(cm_1\ge dm_2\). In particular \(b,c>0\) and \(bc\ge ad\).

The key is that mixing the two cross-densities in the proportions appearing in (2) can only increase their product:
\[
 B=\frac{2b+c}{3},\qquad C=\frac{b+2c}{3},
 \qquad BC=bc+\frac{2}{9}(b-c)^2\ge ad.
\]
Give the two cells total masses \(x_1=B,\ x_2=a\), uniformly distributed within each cell, and call the resulting positive weighting \(u\). Then
\[
 -ax_1+Bx_2=0,\qquad Cx_1-dx_2\ge0.
\]
For a vertex in cell 1 or 2, respectively, these are exactly the two possible values of
\[
 \frac{2u(N^+(v))+u(N^-(v))-u(V)}{3}.
\]
This contradicts (2). \(\square\)

In particular, a triangle-case counterexample cannot admit an automorphism group with just two vertex orbits, **even if that group is nonabelian**: its orbit partition would be equitable in both directions.

### 2. All cycle lengths for two orbits of an abelian group

**Theorem 2.** Let a finite abelian group act by automorphisms on a finite loopless digraph with exactly two vertex orbits. Then (1) holds for every \(k\). The orbits need not have the same size, and the weights need not be invariant under the action.

The main point is to count displacements of walks that **must cross between the orbits**. Counting internal walks alone would only recover the one-orbit result and can miss every shortest cycle, as the example below shows.

**Additive facts.** We use Kneser’s theorem: if \(H\) is the stabilizer of the sumset \(X+Y\) of two finite nonempty subsets of an abelian group, then
\[
 |X+Y|\ge |X+H|+|Y+H|-|H|.
\]
Two consequences will be used. First, when a sum of several nonempty sets has trivial stabilizer, its size is at least one plus the sum of the individual sizes minus one per summand. This follows by iteration, since a period of a partial sum is a period of the final sum. Second, if \(0\in X,Y\) and \(0=0+0\) is the unique representation of zero, then \(|X+Y|\ge |X|+|Y|-1\): for each nonzero \(h\in H\), either \(h\notin X\) or \(-h\notin Y\), accounting for at least \(|H|-1\) holes in the two \(H\)-saturations. ([arxiv.org](https://arxiv.org/abs/1303.3539))

**Reduction to two copies of one group.** Write the acting group as \(\Gamma\). Choose an orbit representative \(v_i\) for each \(i=1,2\), and map the \(i\)-th copy of \(\Gamma\) onto its orbit by \(g\mapsto g v_i\). Put an arc between two lifted vertices exactly when their images form an arc. Divide each original vertex’s weight equally among its preimages. This preserves total weight and the outgoing neighborhood weight of every lifted vertex. A short cycle upstairs projects to a nonempty closed walk downstairs, hence gives a cycle no longer than itself. It therefore suffices to work on two copies of \(\Gamma\), with simultaneous translations acting on them.

Put \(N=|\Gamma|\). Let \(A_1,A_2\) be the sets of internal arc displacements in the two layers, and let \(B,C\) be the displacement sets from layer 1 to 2 and from layer 2 to 1, respectively. Write
\[
 a_i=|A_i|,\qquad b=|B|,\qquad c=|C|.
\]
Choose the larger internal set \(E\in\{A_1,A_2\}\), put \(e=|E|\), and let \(F=E\cup\{0\}\).

Suppose there is no cycle of length at most \(k\). For **every** subgroup \(J\le\Gamma\),
\[
 k|E\cap J|\le |J|-1. \tag{3}
\]
In fact, the only zero sum from \(k\) copies of \((E\cap J)\cup\{0\}\) is the all-zero choice: any other choice gives a nonempty closed walk of length at most \(k\) inside the layer. Iterating the unique-representation inequality above gives (3). In particular \(e<q:=N/k\).

Let \(x,y>0\) be the mean vertex weights in layers 1 and 2. Averaging the outgoing-weight hypothesis over each layer gives
\[
 a_1x+by\ge q(x+y),\qquad cx+a_2y\ge q(x+y).
\]
Hence \(b,c>q\). Moreover,
\[
 b+c\ge 2q+(q-e)(x/y+y/x)\ge 4q-2e. \tag{4}
\]

**The mixed-walk sumset.** Write \(k=2t+\epsilon\), where \(t\ge1\) and \(\epsilon\in\{0,1\}\). Define
\[
 T=B+C,\qquad U=(F+F)\cup T,\qquad
 W=T+(t-1)U+\epsilon F, \tag{5}
\]
with a zero-fold sum equal to \(\{0\}\). Starting in the layer of \(E\), a displacement in \(T\) is realized by crossing to the other layer and back. A displacement in \(U\) takes at most two steps and finishes in the starting layer. These walks can be concatenated from any translate. The compulsory \(T\) in \(W\) ensures the resulting walk is nonempty. Thus
\[
 0\notin W.
\]

Let \(H=\operatorname{stab}(W)\), \(h=|H|\), and \(m=|\Gamma/H|=N/h\). Use bars for images in \(\Gamma/H\). Because \(W\) is \(H\)-periodic and misses zero, \(\bar W\) still misses zero; by construction it has trivial stabilizer. Put
\[
 b'=|\bar B|,\quad c'=|\bar C|,\quad
 L=\min(b',c'),\quad s=|\bar F|-1.
\]
Kneser’s theorem applied to the summands in (5) gives
\[
 \begin{aligned}
 |\bar T|&\ge b'+c'-1,\\
 m-1\ \ge\ |\bar W|
 &\ge |\bar T|+(t-1)(|\bar U|-1)+\epsilon s. \tag{6}
 \end{aligned}
\]
Here \(\bar T\) itself has trivial stabilizer because it is a summand of \(\bar W\). Also \(0\notin\bar T\), since \(T\subseteq W\).

Two numerical facts capture what survives passage to the quotient. First, \(b,c>N/k\) gives \(L>m/k\). Second, \(E\) meets \(s\) nonzero \(H\)-cosets, while (3) bounds its part in \(H\). Consequently
\[
 e\le hs+(h-1)/k.
\]
Combining this with (4) and \(b'+c'\ge(b+c)/h\) yields
\[
 m\le \frac{k}{4}(2s+b'+c')+\frac{h-1}{2h}
 < \frac{k}{4}(2s+b'+c')+\frac12. \tag{7}
\]

There are two cases.

- **If \(s<L\),** put \(u=b'+c'-2s\ge2\). Since \(\bar U\supseteq\{0\}\cup\bar T\), (6) gives
  \[
  m\ge 1+t(b'+c'-1)+\epsilon s
    =ks+t(u-1)+1.
  \]
  But \(t(u-1)+1\ge ku/4+1/2\): this holds at \(u=2\) because \(k\le2t+1\), and the left side increases at rate \(t\ge k/4\). Thus \(m\ge ks+ku/4+1/2\), contrary to (7).

- **If \(s\ge L\),** then \(|\bar T|\ge2L-1\). When \(t\ge2\), I claim \(|\bar U|\ge2L+1\). Otherwise \(\bar U=\{0\}\cup\bar T\) has size \(2L\). Since \(\bar T+\bar T\subseteq\bar W\), zero is not in \(\bar T+\bar T\). Now \(\bar F\subseteq\bar U\), so zero has a unique representation in \(\bar F+\bar F\). It follows that
  \[
  |\bar F+\bar F|\ge2|\bar F|-1=2s+1\ge2L+1,
  \]
  impossible because \(\bar F+\bar F\subseteq\bar U\). This proves the claim. Substitution in (6) gives
  \[
   |\bar W|\ge (2L-1)+(t-1)2L+\epsilon L=kL-1\ge m.
  \]
  The same inequality holds when \(t=1\), without needing the claim since its coefficient is zero. This again contradicts (6).

This proves Theorem 2. \(\square\)

**Why this is not just the vertex-transitive case.** Fix \(k\ge3\) and an integer \(d>2(k-1)\). On two copies of \(\mathbb Z/(kd)\), take the displacement sets
\[
 A_1=[1,d-1],\qquad A_2=[1,d-2],\qquad
 B=[0,d],\qquad C=[1,d+2].
\]
Both outdegrees are \(2d\), but the two indegrees are \(2d+1\) and \(2d-1\). Within either layer, distinct vertices have distinct cross-layer out-neighborhoods. Thus the digraph is neither vertex-transitive nor a nontrivial independent blow-up of a vertex-transitive digraph.

Here \(n/r=k\), and the bound is attained. A nonempty closed walk must have positive total displacement, since zero-displacement arcs only go from layer 1 to layer 2. In at most \(k-1\) steps its displacement is at most \((k-1)(d+2)<kd\), so it cannot close. Theorem 2 supplies a \(k\)-cycle. Moreover, **neither layer contains one**: all internal displacements are positive and at most \(d-1\). The need to count walks that cross the two orbits is therefore genuine.

The remaining gap is the unrestricted outdegree problem. The triangle argument uses a partition that controls both incoming and outgoing neighbor counts; the all-length argument uses commutative displacements and a return to the starting orbit after two crossings. Neither property is available in a general digraph.