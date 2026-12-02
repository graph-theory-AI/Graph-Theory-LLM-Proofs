```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Jones’ inequality holds for every claw-free planar graph, and more generally for every claw-free graph with no K5 minor.",
  "would_publish": true,
  "caveats": "The general planar conjecture remains open; the proof uses claw-freeness to control vertex neighborhoods.",
  "status_check": "open",
  "status_sources": [
    "Hong-Bin Chen, Hung-Lin Fu, Chie-Huai Shih, Feedback vertex set on planar graphs, DOI 10.11650/twjm/1500406840",
    "Jie Ma, Xingxing Yu, Wenan Zang, Approximate min-max relations on plane graphs, DOI 10.1007/s10878-011-9440-0",
    "Glenn G. Chappell, John Gimbel, Chris Hartman, On cycle packings and feedback vertex sets, DOI 10.55016/ojs/cdm.v9i2.62105",
    "Andrea Munaro, On line graphs of subcubic triangle-free graphs, DOI 10.1016/j.disc.2017.01.006",
    "Marthe Bonamy, François Dross, Tomáš Masařík, Andrea Munaro, Wojciech Nadara, Marcin Pilipczuk, Michał Pilipczuk, Jones’ Conjecture in subcubic graphs, arXiv:1912.01570, DOI 10.37236/9192",
    "Pál Bärnkopf, Ervin Győri, Jones’ Conjecture for Halin Graphs and a Bit More, arXiv:2401.07376, DOI 10.1007/s00026-025-00800-y",
    "Hanzhi Bai, Jin Yan, Packing and Covering Cycles Through Prescribed Vertices, arXiv:2608.26772"
  ],
  "new_relative_to": "This removes the maximum-degree-four hypothesis from Munaro’s Theorem 17 for claw-free planar graphs, answering the question in his Section 7. It also removes the diamond-free hypothesis from his Theorem 16 for K4-free claw-free graphs without assuming planarity."
}
```

## Phase 1 — Status as of November 30, 2026

I found no proof, disproof, or post–May 8, 2026 improvement for the unrestricted planar inequality. I searched arXiv and the web for “Jones’ conjecture” with “cycle packing,” “feedback vertex set,” and “claw-free”; searched for works citing the subcubic and Halin papers by title; and checked the `openai/math` manuscript index. One recent near-match, Bai–Yan, bounds a transversal by the number of **prescribed vertices covered** by a packing, not the number of cycles in it. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

The strongest general factor I could verify is still \(3\), proved independently by Chen–Fu–Shih, Ma–Yu–Zang, and Chappell–Gimbel–Hartman. The factor \(2\) is known for subcubic planar graphs and for based planar graphs. ([scholar.nycu.edu.tw](https://scholar.nycu.edu.tw/en/publications/feedback-vertex-set-on-planar-graphs/))

The relevant omission from the supplied review is **Munaro’s Theorem 17**: the factor \(2\) holds for claw-free planar graphs of maximum degree at most four. Section 7 explicitly asks about removing the degree condition. His Theorem 16, used below, proves the inequality for \((K_4,\mathrm{claw},\mathrm{diamond})\)-free graphs without assuming planarity. ([pureadmin.qub.ac.uk](https://pureadmin.qub.ac.uk/ws/portalfiles/portal/186487120/dmline.pdf))

## Phase 2 — The claw-free case

Write \(\tau(G)=cc(G)\) and \(\nu(G)=cp(G)\). Graphs in the proof are finite and simple. A claw is an induced \(K_{1,3}\).

**Theorem.** If a claw-free graph \(G\) satisfies \(\tau(G)>2\nu(G)\), then it contains a \(K_4\) and a disjoint connected vertex set adjacent to all four vertices of that \(K_4\). In particular, \(G\) has a \(K_5\) minor. Thus every claw-free planar graph satisfies Jones’ inequality. The factor is sharp already for \(K_4\).

Call a graph **critical** if it violates the inequality but every proper induced subgraph satisfies it. The proof has two parts: no critical graph has a triangle cutset, and every claw-free critical graph contains a \(K_4\).

### 1. A critical graph has no triangle cutset

This part needs neither planarity nor claw-freeness. Suppose \(H\) is critical and
\[
V(H)=A\mathbin{\dot\cup}T\mathbin{\dot\cup}B,
\]
where \(T\) is a triangle, \(A,B\ne\varnothing\), and there are no edges from \(A\) to \(B\). Abbreviate \(\nu(H[X])\) to \(\nu(X)\), and put \(p=\nu(A)\), \(q=\nu(B)\), \(k=\nu(H)\).

Packing \(T\) together with packings in \(A\) and \(B\) gives \(k\ge p+q+1\). Deleting \(T\) and feedback vertex sets of the two sides gives \(\tau(H)\le 3+2p+2q\). Hence criticality forces
\[
k=p+q+1. \tag{1}
\]

For \(t\in T\), say \(A\) is *active at \(t\)* if \(\nu(A\cup\{t\})=p+1\); define activity for \(B\) similarly. At least one side is active at each \(t\). Otherwise delete the other two vertices of \(T\) and take feedback vertex sets in \(A\cup\{t\}\) and \(B\cup\{t\}\). This costs at most \(2+2p+2q=2k\), since the two remaining forests meet in at most one vertex.

Opposite sides cannot be active at **distinct** vertices of \(T\): their packings would be disjoint and have total size \(p+q+2\). Consequently one side, say \(A\), is active at all three vertices. Indeed, if both sides were active somewhere, their activity sets would have to be the same singleton, leaving two vertices with neither side active.

For every \(t\in T\), packing in \(A\cup\{t\}\) now gives, by (1),
\[
\nu\bigl(B\cup(T\setminus\{t\})\bigr)\le q.
\]
Also \(\nu(A\cup T)\le p+1\), by packing \(B\) alongside it. Take a feedback vertex set \(X\) of \(H[A\cup T]\) of size at most \(2p+2\). It contains some \(t\in T\), since \(T\) is a triangle. Take a feedback vertex set \(Y\) of \(H[B\cup(T\setminus\{t\})]\) of size at most \(2q\).

Then \(X\cup Y\) is a feedback vertex set of \(H\). The surviving forests on the two sides meet in an empty set, one vertex, or **two vertices together with their common edge**. None of these gluings creates a cycle. Thus \(\tau(H)\le 2p+2+2q=2k\), a contradiction.

### 2. A claw-free critical graph contains a \(K_4\)

Suppose to the contrary that \(H\) is claw-free, critical, and \(K_4\)-free.

We use the following reduction repeatedly. Suppose \(U\) contains \(r\) vertex-disjoint cycles, and there is a set \(D\subseteq U\) of at most \(2r\) vertices such that every vertex of \(U\setminus D\) can be successively removed at degree at most one from \(H-D\). Then
\[
\tau(H)\le |D|+\tau(H-U)
       \le 2r+2\nu(H-U)
       \le 2\nu(H),
\]
a contradiction. In particular, **every vertex of a triangle has degree at least four**: otherwise delete the other two triangle vertices and remove the first at degree at most one.

For every \(x\), the neighborhood graph \(L=H[N(x)]\) has neither a triangle nor an independent triple. Both \(L\) and its complement therefore have maximum degree at most two: three neighbors of a vertex in either graph would be an independent triple there. It follows that \(d(x)\le5\), and if \(d(x)=5\), then \(L\) is a triangle-free 2-regular graph on five vertices, hence a \(5\)-cycle.

**Exclude degree five.** Suppose \(x\) has degree five, and label its neighbors \(v_0,\ldots,v_4\) in their induced cyclic order, with indices modulo five. Each \(v_i\) lies on a triangle, so has degree four or five.

If a rim vertex, say \(v_0\), has degree four, let \(w\) be its neighbor other than \(x,v_1,v_4\). Since \(v_1v_4\) is not an edge, claw-freeness at \(v_0\) forces \(w\) to see \(v_1\) or \(v_4\); reverse the indexing so that \(wv_1\) is an edge. Pack the two triangles
\[
v_0v_1w,\qquad xv_3v_4.
\]
Delete \(w,v_1,v_3,v_4\). Now \(v_0\) has only neighbor \(x\); after removing \(v_0\), \(x\) has only neighbor \(v_2\). This is the reduction with \(r=2\).

It remains that all five rim vertices have degree five. For each \(i\), the edge \(v_iv_{i+1}\) has a unique common neighbor \(w_i\) other than \(x\): this follows by looking at \(v_{i+1}\) in the \(5\)-cycle \(H[N(v_i)]\). The \(w_i\) are outside the wheel. In \(H[N(v_i)]\), the path \(v_{i-1},x,v_{i+1}\) is completed to a \(5\)-cycle by \(w_i,w_{i-1}\). In particular, \(w_{i-1}\) and \(w_i\) are distinct and adjacent. Also \(w_i\ne w_{i+2}\): otherwise that vertex would be a common neighbor of \(v_{i+1},v_{i+2}\) other than \(x\), hence equal to \(w_{i+1}\). Thus the five \(w_i\) are distinct.

Now pack **three** triangles:
\[
xv_0v_1,\qquad v_2v_3w_2,\qquad v_4w_3w_4.
\]
From their union delete
\[
D=\{v_0,v_1,v_3,w_2,w_3,w_4\}.
\]
The three vertices left in the union can be removed in the order \(v_4,x,v_2\): their only possible remaining neighbors at those steps are respectively \(x,v_2,w_1\). This is the reduction with \(r=3\). We have proved \(\Delta(H)\le4\).

**Exclude a diamond.** At this point the degree-four diamond reduction from Munaro’s proof applies. Here are the details so that the absence of any planarity assumption is explicit. ([pureadmin.qub.ac.uk](https://pureadmin.qub.ac.uk/ws/portalfiles/portal/186487120/dmline.pdf))

Let \(uv\) be the shared edge of an induced diamond, with nonadjacent tips \(s,t\). All four vertices have degree four. Let \(a,b\) be the unique neighbors outside the diamond of \(u,v\), respectively. Each of \(a,b\) sees at least one of \(s,t\), by claw-freeness. Also \(a\ne b\), since a common such neighbor together with \(u,v\) and a tip it sees would form a \(K_4\).

* If \(a,b\) can be assigned distinct tips they see, say \(as,bt\in E(H)\), pack \(uas\) and \(vbt\). Delete \(a,b,s,t\); the remaining \(u,v\) form an isolated edge.
* Otherwise both see \(s\) and neither sees \(t\), after relabeling. The vertex \(b\) lies on the triangle \(bsv\), so it has two further neighbors \(y,z\). Neither belongs to the diamond: \(u\)'s only outside neighbor is \(a\), and \(bt\notin E(H)\). Neither is adjacent to \(v\), whose neighborhood is already accounted for. Thus \(yz\in E(H)\), by claw-freeness at \(b\). Pack \(suv\) and \(byz\), and delete \(u,v,y,z\). Now \(b\) has only neighbor \(s\), and after removing \(b\), \(s\) has at most its neighbor \(a\).

Both cases give the reduction with \(r=2\). Therefore \(H\) is \((K_4,\mathrm{claw},\mathrm{diamond})\)-free. Munaro’s Theorem 16 gives \(\tau(H)\le2\nu(H)\), the final contradiction. ([pureadmin.qub.ac.uk](https://pureadmin.qub.ac.uk/ws/portalfiles/portal/186487120/dmline.pdf))

### 3. Finish

Any claw-free graph violating the inequality contains a critical induced subgraph \(H\), still claw-free. By part 2 it contains a four-vertex clique \(Q\). Since \(K_4\) itself satisfies the inequality, \(H-Q\) has a component \(C\). If \(C\) had no neighbor at some \(t\in Q\), then the triangle \(Q\setminus\{t\}\) would separate \(C\) from \(t\), contrary to part 1. Thus \(C\) is adjacent to all four vertices of \(Q\). Contracting \(C\) gives the claimed \(K_5\) minor. This is impossible in a planar graph. \(\square\)

For the unrestricted problem, part 1 still applies: **a smallest planar counterexample has no triangle cutset**. It does not rule out three-vertex cuts whose vertices do not form a triangle, the broader connectivity issue raised by Bonamy et al. Nor does the degree-five argument apply once a neighborhood can contain an independent triple. ([combinatorics.org](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i4p5/pdf/))