```json
{
  "verdict": "proved",
  "confidence": "high",
  "one_line": "A depth-first search forest converts the stable-cut certificate of an acyclic spanning subdigraph into k disjoint stable sets of the original digraph, proving the stated inequality.",
  "would_publish": true,
  "caveats": "This proves the numerical inequality, not Berge's stronger orthogonality conjecture. The proof given here has not been peer reviewed.",
  "status_check": "open",
  "status_sources": [
    "Nathan Linial, Extending the Greene–Kleitman theorem to directed graphs, DOI:10.1016/0097-3165(81)90029-7",
    "Eli Berger and Irith Ben-Arroyo Hartman, Proof of Berge's strong path partition conjecture for k=2, DOI:10.1016/j.ejc.2006.10.003",
    "Dávid Herskovics, Proof of Berge's path partition conjecture for k ≥ λ−3, DOI:10.1016/j.dam.2015.07.039",
    "Maycon Sambinelli, Carla Negri Lintzmayer, Cândida Nunes da Silva and Orlando Lee, Berge's Conjecture and Aharoni-Hartman-Hoffman's Conjecture for locally in-semicomplete digraphs, arXiv:1708.06691",
    "Caroline A. de Paula Silva, Cândida Nunes da Silva and Orlando Lee, Orthogonality between acyclic subdigraphs and paths in digraphs, arXiv:2603.17115v2; DOI:10.5753/etc.2026.21043"
  ],
  "new_relative_to": "Theorem 1.5 of de Paula Silva, da Silva and Lee gives the unrestricted inequality with induced acyclic sets in place of stable sets. The forest argument below gives stable sets for every digraph and every k."
}
```

## Phase 1 — Literature status as of November 30, 2026

**I found no prior resolution of the stated inequality.** The `open` status above describes the literature check, before the proof below. The March 27, 2007 date is the Open Problem Garden posting date; Linial's paper appeared in May 1981. The distinction between the numerical conjecture and Berge's stronger conjecture is explicit in Berger and Ben-Arroyo Hartman, Conjectures 1.2 and 1.1, respectively. ([openproblemgarden.org](https://www.openproblemgarden.org/op/linial_berge_path_partition_duality))

I searched the conjecture names, “weak path partition conjecture,” “Linial” with “\(k\)-norm” and “digraphs,” the titles and identifiers of the key papers for citing work, and GPT/Lean-related results. The May 11, 2026 revision of arXiv:2603.17115, just after the supplied review, still states the target as Conjecture 1.3; its Theorem 1.5 uses induced acyclic sets. I also found the July 2026 conference publication. The October paper of Ghosh and Huang, arXiv:2610.14217, concerns a different conjecture about bounding the longest paths in two induced subdigraphs. I found no corresponding result in the `openai/math` manuscript index; the Lean entry I inspected displays a statement, not a completed proof. ([arxiv.org](https://arxiv.org/abs/2603.17115v2))

One apparent prior proof can be ruled out specifically. Hideto Ishihara's *Fundamental theory of information technology*, Theorem 109, uses inequality (490). For a directed four-vertex path and \(k=3\), both the maximum 2-colorable and maximum 3-colorable induced subgraphs have four vertices. The partition consisting of the whole path is 2-optimal and has one path of order at least three. Thus (490) would require \(4+1\le4\). This invalidates that step, not Linial's conjecture. ([jstage.jst.go.jp](https://www.jstage.jst.go.jp/article/jsaisigtwo/2025/AGI-031/2025_01/_pdf/-char/ja))

## Phase 2 — Proof

Write \(\pi_k(D)\) for the minimum \(k\)-norm and \(\alpha_k(D)\) for the maximum size of the union of \(k\) disjoint stable sets. Digraphs are finite and loopless; opposite arcs are allowed. I prove the following stronger bound:

**Theorem.** Run any directed depth-first search on \(D\), and let \(H\) be the spanning subdigraph obtained by deleting its back arcs. Then, for every \(k\ge1\),
\[
\pi_k(D)\ \le\ \pi_k(H)\ \le\ \alpha_k(D).
\]

The key is that a stable set of \(H\) need not stay stable in \(D\), but the acyclic duality theorem supplies a *cut set* as well. Its size pays for the vertices one must discard.

### The acyclic certificate

For an acyclic digraph \(H\), there exist pairs \((S_i,T_i)\), \(1\le i\le k\), such that:

1. The \(S_i\) are pairwise disjoint stable sets of \(H\).
2. \(S_i\cap T_i=\varnothing\), and every directed path of \(H\) between two distinct vertices of \(S_i\) meets \(T_i\) internally.
3. \(\displaystyle \pi_k(H)=\sum_{i=1}^k\bigl(|S_i|-|T_i|\bigr).\)

This is the acyclic case of Herskovics's stable-cut min–max theorem: see Definitions 2.2–2.6 and Theorem 2.9 in the revised EGRES report. Its path-cycle optimum is the path-partition optimum when \(H\) is acyclic. A separate derivation by weighted matching is given below. ([egres.elte.hu](https://egres.elte.hu/tr/egres-13-08.pdf))

### The forest argument

Let \(F\) be the depth-first search forest, with its tree arcs directed from parent to child. Equivalently, \(H\) retains the arcs \(u\to v\) for which \(v\) finishes before \(u\). Thus \(H\) is acyclic and contains \(F\). Every omitted arc goes from a vertex to a proper ancestor in \(F\): when \(u\) scans \(u\to v\), an undiscovered \(v\) would be explored and finished before \(u\), and an already finished \(v\) also finishes before \(u\). The only remaining possibility is that \(v\) is an active ancestor. ([cs.cmu.edu](https://www.cs.cmu.edu/~cdm/resources/Tarjan1972-sccs.pdf))

Fix a certificate pair \((S,T)\). Keep the set
\[
M=\{u\in S:\text{ no proper descendant of }u\text{ in }F\text{ belongs to }S\}.
\]
Then \(M\) is stable in **\(D\)**. It is stable in \(H\) because it is contained in \(S\), and no omitted arc can join two members of \(M\), since they are incomparable in the forest.

The decisive count is
\[
|S\setminus M|\le |T|.
\]
Indeed, for each \(u\in S\setminus M\), choose a proper descendant \(v\in S\) of minimum tree distance from \(u\). The directed tree path from \(u\) to \(v\) has no internal vertex in \(S\). It is a path of \(H\), so it has an internal vertex \(t\in T\). Charge \(u\) to such a \(t\). **The charge is injective:** \(u\) is the nearest strict ancestor of \(t\) belonging to \(S\), and that ancestor is unique.

Apply this to each \((S_i,T_i)\). The resulting \(M_i\subseteq S_i\) remain pairwise disjoint, and hence
\[
\alpha_k(D)
\ \ge\ \sum_{i=1}^k |M_i|
\ \ge\ \sum_{i=1}^k (|S_i|-|T_i|)
\ =\ \pi_k(H)
\ \ge\ \pi_k(D).
\]
The last inequality holds because every path partition of \(H\) is a path partition of \(D\). This proves the theorem. \(\square\)

### Direct verification of the acyclic certificate

Let \(n=|V(H)|\). Form a bipartite graph with left and right copies of \(V(H)\). Give \(u_Lv_R\) weight \(k\) for every arc \(u\to v\) of \(H\), and give each diagonal \(v_Lv_R\) weight \(k-1\). If \(W\) is the maximum matching weight, then
\[
\pi_k(H)=kn-W. \tag{1}
\]

To see this, take a matching with \(d\) diagonal edges and \(m\) arc edges. On the \(n-d\) vertices not used diagonally, the selected arcs form \(n-d-m\) disjoint paths, including isolated vertices: indegrees and outdegrees are at most one, and \(H\) has no directed cycle. Charging \(k\) for each of these paths and one for each diagonal vertex gives an upper bound on the partition's norm, namely
\[
k(n-d-m)+d=kn-w(M).
\]
Conversely, given any path partition, take the arc edges along every path of order at least \(k\), and the diagonals of all vertices on shorter paths. This is a matching of weight exactly \(kn\) minus the partition's norm. Both directions of (1) follow.

By integral weighted bipartite matching duality, there are nonnegative integer labels \(a_v,b_v\) on the left and right copies, of total sum \(W\), whose sum on each edge is at least its weight. The labels may be capped at \(k\), since no edge weighs more than \(k\). This is Egerváry's weighted matching theorem, with missing edges assigned weight zero in its matrix formulation. ([math.u-szeged.hu](https://www.math.u-szeged.hu/~hajnal/courses/BSc_Opkut/Egervary.pdf))

Set \(p_v=k-b_v\) and \(q_v=a_v\). These are integers in \([0,k]\), and the arc and diagonal constraints respectively give
\[
p_v\le q_u\quad(u\to v),\qquad p_v-q_v\le1.
\]
For \(1\le i\le k\), define
\[
S_i=\{v:q_v<i\le p_v\},\qquad
T_i=\{v:p_v<i\le q_v\}.
\]
The \(S_i\) are pairwise disjoint because \(p_v-q_v\le1\). Counting the integer levels at each vertex gives
\[
\sum_i(|S_i|-|T_i|)=\sum_v(p_v-q_v)=kn-W=\pi_k(H).
\]

Finally, suppose \(v_0\to\cdots\to v_\ell\) has distinct endpoints in \(S_i\). Then \(q_{v_0}<i\), whereas \(q_{v_{\ell-1}}\ge p_{v_\ell}\ge i\). In particular \(\ell\ge2\), so \(S_i\) is stable. At the first index \(j\) with \(q_{v_j}\ge i\), we have \(1\le j\le\ell-1\) and
\[
p_{v_j}\le q_{v_{j-1}}<i\le q_{v_j}.
\]
Thus \(v_j\in T_i\) is the required internal cut vertex. This verifies all three certificate properties.

The argument constructs both witnesses: a path partition in \(H\subseteq D\) and a partial coloring proper in \(D\). It does not require, or establish, orthogonality to a prescribed \(k\)-optimal partition of \(D\).