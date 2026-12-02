```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The variable-k problem is NP-complete even on bipartite graphs of maximum degree three with leaf terminals, so it belongs to co-NP if and only if NP = co-NP.",
  "would_publish": false,
  "caveats": "NP-completeness is unconditional; nonmembership in co-NP is not. I do not claim priority for unrestricted hardness.",
  "status_check": "open",
  "status_sources": [
    "J. A. Bondy and U. S. R. Murty, Graph Theory, Appendix A, Problem 20, DOI: 10.1007/978-1-84628-970-5",
    "J. Geelen, B. Gerards, B. Reed, P. Seymour and A. Vetta, On the odd-minor variant of Hadwiger's conjecture, §4, DOI: 10.1016/j.jctb.2008.03.006",
    "K. Kawarabayashi, B. Reed and P. Wollan, The Graph Minor Algorithm with Parity Conditions, Theorem 1.1, DOI: 10.1109/FOCS.2011.52",
    "H. Hirai and G. Pap, Tree metrics and edge-disjoint S-paths, Theorem 5.3, DOI: 10.1007/s10107-013-0713-5",
    "H. Hirai and H. Namba, Shortest (A+B)-path packing via hafnian, §3.1, arXiv:1603.08073",
    "T. Huynh, The k-disjoint paths problem for group-labelled graphs, Theorem 1.1, arXiv:2611.34307",
    "M. Cygan, D. Marx, M. Pilipczuk, M. Pilipczuk and I. Schlotter, Parameterized Complexity of Eulerian Deletion Problems, Lemma 5, DOI: 10.1007/s00453-012-9667-x"
  ],
  "new_relative_to": "Hirai and Namba identify hard instances of one prescribed path disjoint from an unpaired linkage. Here oddness alone enforces that prescribed pair, and hardness persists simultaneously with maximum degree three, arbitrarily large fixed girth, and a supplied packing of k−1 odd paths."
}
```

## Phase 1 — Status as of November 30, 2026

I found no unconditional answer to the co-NP question in Bondy–Murty, Appendix A, Problem 20. I searched the original wording, “internally vertex-disjoint odd \(s\)-\(t\) paths,” “odd \(A\)–\(B\) path packing,” the parity-linkage citation trail, and the `openai/math` research overview. A relevant post-review result is Tony Huynh’s November 25, 2026 AI-assisted preprint: its Theorem 1.1 gives a new proof for prescribed group gains, but fixes \(k\). The earlier Kawarabayashi–Reed–Wollan Theorem 1.1 also fixes \(k\); its stated running time is \(O(nm\alpha(m,n))\). Neither supplies a variable-\(k\) NO certificate. ([facom.ufu.br](https://www.facom.ufu.br/~nunes/teoria%20dos%20grafos/graph-theory.pdf))

The most useful result missing from the review is older. Hirai–Pap prove hardness for routing **one prescribed path alongside an unpaired linkage between two sets**. Hirai–Namba, in the proof of Theorem 3.1, observe that the hard instances admit vertex-disjoint solutions whenever they admit solutions. This is precisely the distinction that path parity can enforce. The first step below transfers their hardness; the second proves the stronger restricted result. ([math.nagoya-u.ac.jp](https://www.math.nagoya-u.ac.jp/~hirai.hiroshi/papers/edge_final.pdf))

## Phase 2 — NP-completeness with one exceptional terminal on each side

**Theorem.** For every fixed \(g\ge 3\), the stated decision problem is NP-complete on bipartite graphs of maximum degree three and girth at least \(g\). The sets \(X,Y\) can be disjoint sets of leaves, with a bipartition \((B_0,B_1)\) satisfying
\[
|X\cap B_1|=|Y\cap B_0|=1.
\]
Hardness persists if a packing of \(k-1\) odd \((X,Y)\)-paths is supplied. The question is whether a size-\(k\) packing exists, with rerouting allowed.

### 1. How parity forces one prescribed pair

Let \(K\) have disjoint sets \(A,B\) of size \(r\) and two further distinct vertices \(s,t\). We want one \(s\)-\(t\) path and \(r\) unpaired \(A\)-\(B\) paths, all mutually vertex-disjoint.

Replace every edge of \(K\) by a private path of length \(2g\). The resulting graph is bipartite, with all vertices of \(K\) in color class \(0\). At each \(v\in A\cup B\cup\{s,t\}\), attach a private path ending in a new leaf \(v'\), of length
\[
\begin{cases}
2,&v\in A\cup\{t\},\\
1,&v\in B\cup\{s\}.
\end{cases}
\]
Write \(A'=\{a':a\in A\}\), and similarly for \(B'\). Set
\[
X=A'\cup\{s'\},\qquad Y=B'\cup\{t'\},\qquad k=r+1.
\]

Two internally disjoint paths cannot use the same terminal leaf: they would share its neighbor as an internal vertex. Thus a size-\(k\) packing uses **every** terminal exactly once, even under the question’s convention allowing shared endpoints. Since an odd path has oppositely colored ends, \(s'\) can only be paired with \(t'\); every other path must join \(A'\) to \(B'\).

Deleting the pendant paths and undoing the subdivisions therefore gives exactly the required packing in \(K\). In particular, the old attachment vertices are disjoint across paths because they were internal vertices before deletion. Conversely, any required packing in \(K\) lifts to odd paths in the constructed graph. All cycles lie in the subdivided copy of \(K\), so the girth bound holds.

### 2. A subcubic construction with a supplied \((k-1)\)-packing

Start from **Undirected \(s\)-\(t\) Path with Forbidden Pairs of Edges**. The input is a graph \(H\), vertices \(s,t\), and pairs \(C_1,\ldots,C_r\) of edges. A feasible \(s\)-\(t\) path must omit at least one edge of each pair. Cygan–Marx–Pilipczuk–Pilipczuk–Schlotter, Lemma 5, prove NP-hardness under polynomial many-one reductions even when \(\Delta(H)\le3\) and \(s,t\) have degree one. ([wrap.warwick.ac.uk](https://wrap.warwick.ac.uk/id/eprint/66054/1/WRAP_art%253A10.1007%252Fs00453-012-9667-x.pdf))

Construct \(K\) as follows. For each occurrence of an edge \(e\) in a pair \(C_i\), insert two consecutive private vertices \(u_{i,e},v_{i,e}\) on \(e\). If \(e\) occurs in several pairs, place their two-vertex segments in sequence. For each \(C_i=\{e,f\}\), add vertices \(a_i,b_i\) and the four edges
\[
a_i u_{i,e},\quad a_i u_{i,f},\quad
b_i v_{i,e},\quad b_i v_{i,f}.
\]
Take \(A=\{a_1,\dots,a_r\}\) and \(B=\{b_1,\dots,b_r\}\). Thus \(K-(A\cup B)\) is a subdivision of \(H\).

* **If \(H\) has a feasible path \(P\):** lift \(P\) to that subdivision. For each \(i\), choose \(e_i\in C_i\setminus E(P)\) and use
  \[
  a_i\,u_{i,e_i}\,v_{i,e_i}\,b_i.
  \]
  These paths avoid the lifted \(P\). They are mutually disjoint even if the same unused edge is chosen several times, because the segments are private to the occurrences.

* **If \(K\) has the required packing:** its \(s\)-\(t\) path avoids every \(a_i,b_i\), since the other \(r\) paths use all of \(A\cup B\). It therefore projects to an \(s\)-\(t\) path \(P\) in \(H\). If \(P\) used both edges of some \(C_i\), its lift would occupy **both neighbors of \(a_i\)**. No other path could then start at \(a_i\). Hence \(P\) is feasible. This argument does not assume the path from \(a_i\) ends at \(b_i\).

The vertices \(a_i,b_i\) have degree two before attachment, the inserted vertices have degree three, and \(s,t\) still have degree one. Step 1 consequently produces a graph of maximum degree three. Moreover, choosing either edge of each \(C_i\), without reference to any \(s\)-\(t\) path, gives the \(r=k-1\) disjoint paths that can be supplied with the instance. The construction has polynomial size. Membership in NP follows by listing the \(k\) paths and checking their edges, simplicity, endpoints, parity, and internal disjointness. This proves the theorem.

**Consequence for Thomassen’s question.** Let \(L\) be the YES-language in the question. If \(L\in\mathsf{coNP}\), its NP-hardness and closure of \(\mathsf{coNP}\) under polynomial many-one preimages give \(\mathsf{NP}\subseteq\mathsf{coNP}\); taking complements gives equality. Conversely, equality implies \(L\in\mathsf{coNP}\) because \(L\in\mathsf{NP}\). Thus the graph problem has an unconditional NP-completeness classification, but an unconditional yes or no to the literal certificate question would also settle \(\mathsf{NP}\) versus \(\mathsf{coNP}\). ([claymath.org](https://www.claymath.org/library/monographs/MPPc.pdf))