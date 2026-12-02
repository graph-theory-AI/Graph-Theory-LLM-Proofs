```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Every graph whose proper minors have Euler genus at most 2 embeds in N_3, and a common obstruction for N_k and N_{k+1} can have at most floor((k+1)/4) blocks.",
  "would_publish": true,
  "caveats": "Existence for k >= 3 remains open. The Klein-bottle-only conclusion already appears in Petrenjuk and Petrenjuk; the result here allows different surfaces for different minors.",
  "status_check": "open",
  "status_sources": [
    "Bojan Mohar and Petr Škoda, Excluded minors for the Klein bottle I. Low connectivity case, arXiv:2002.00258",
    "Bojan Mohar and Petr Škoda, Excluded minors for the Klein bottle II. Cascades, arXiv:2002.00261",
    "V. I. Petrenjuk and D. A. Petrenjuk, About Structure of Graph Obstructions for Klein Surface with 9 Vertices, DOI:10.34229/2707-451X.20.4.5, Theorem 1(1)",
    "Russell Campbell, Finding Obstructions within Irreducible Triangulations, University of Victoria dissertation, hdl:1828/8212, Chapter 5",
    "Hideto Ishihara, Fundamental theory of information technology, DOI:10.11517/jsaisigtwo.2025.AGI-031_01, Theorem 111 (invalid inference)",
    "Sarah Houdaigoui and Ken-ichi Kawarabayashi, An almost quadratic bound for the minimal excluded minors for a surface, arXiv:2604.02796v2",
    "Alec Shelley, The order of excluded minors for surfaces, Hexagon:2611.01149v1"
  ],
  "new_relative_to": "Petrenjuk and Petrenjuk state N_3 embeddability for Klein-bottle obstructions; Campbell proves it for subclasses of torus obstructions; Mohar and Škoda classify the connectivity-two case. The proof below covers all graphs whose proper minors have Euler genus at most two, and gives a local degree inequality and a block bound for higher-genus common obstructions."
}
```

## Phase 1 — Status

**I found no valid resolution of the general existence question through November 30, 2026.** Richter posted the minor-minimal version in 2007. The earlier question recorded by Archdeacon and attributed to Bodendiek asks only about edge deletions. The distinction matters: the partial result below uses deletions and contractions of the *same* edge. Mohar and Škoda explicitly distinguish the common-obstruction problem from their related problem about hoppers. ([openproblemgarden.org](https://www.openproblemgarden.org/op/consecutive_non_orientable_embedding_obstructions))

There is relevant literature omitted from the supplied review. Despite the nine-vertex focus of their paper, Petrenjuk and Petrenjuk state Theorem 1(1), pp. 83–84, for every Klein-bottle obstruction, asserting an embedding in \(N_3\). I therefore do **not** claim priority for that conclusion. Campbell’s Lemma 5.3 and Theorem 5.5 give one-crosscap extensions for subclasses of obstructions. Mohar and Škoda classify all 668 Klein-bottle obstructions of connectivity two. ([cctech.org.ua](https://cctech.org.ua/images/docs/Articles/2020/paper_20_4_5.pdf))

I searched the exact problem title, the edge-deletion formulation, “Euler genus hopper,” and combinations of “Klein bottle obstruction,” “Dyck’s surface,” and “successive surface scaffolding.” I also checked recent arXiv work, work citing Mohar–Škoda, and the `openai/math` manuscript index. The September 2026 revision by Houdaigoui–Kawarabayashi and the November 2026 AI-assisted preprint by Shelley concern the **order** of excluded minors, not overlap between their sets. One exact-title hit, Ishihara’s Theorem 111, does purport to solve the problem. Its first inference fails: disjointness of two sets of excluded minors does not imply that a triangulation of either surface embeds in the other. ([arxiv.org](https://arxiv.org/abs/2604.02796))

## Phase 2 — Comparing a deletion with a contraction

Write \(\operatorname{eg}(G)\) for the least Euler genus of a surface, of either orientability, in which \(G\) embeds. All graphs below are finite. The main partial result is:

**Theorem.** For \(k=0,1,2\), if every proper minor of \(G\) has Euler genus at most \(k\), then \(G\) embeds in \(N_{k+1}\).

In particular, for \(k=2\) the proper minors need not all embed in the Klein bottle, or all in the torus: the choice can vary from minor to minor. The proof gives a restriction for every \(k\), which is useful even when it no longer yields a contradiction.

Suppose that every proper minor of \(G\) has Euler genus at most \(k\), but \(G\) does **not** embed in \(N_{k+1}\). Let \(c\) be its number of components. For an edge \(xy\), put
\[
U=(N(x)\cup N(y))\setminus\{x,y\},\qquad
W=V(G)\setminus(U\cup\{x,y\}).
\]
I will prove that \(\delta(G)\ge4\) and that, **for every edge \(xy\)**,
\[
\boxed{\quad
8c+2+\sum_{v\in W}(d(v)-4)
       +\sum_{v\in U}\max\{d(v)-5,0\}
\ \le\ 4k .
\quad} \tag{1}
\]
The theorem follows immediately: the left side is at least \(10\). At the first unsettled pair \(N_3,N_4\), the two degree sums together can be at most **two**, for every choice of the edge.

### 1. Two consequences of having one crosscap available

Adding one crosscap to a surface of Euler genus \(t\le k\) gives \(N_{t+1}\), which can be enlarged to \(N_{k+1}\). Thus any construction that restores \(G\) from an embedded proper minor using one crosscap gives a contradiction. We may assume \(G\) is simple and has no isolated vertex: a loop, a redundant parallel edge, or an isolated vertex can be restored without changing the surface.

**Deletion.** Fix an embedding of \(G-xy\) of Euler genus at most \(k\). Let \(S_x\) be the set of vertices sharing a face with \(x\), including \(x\), and define \(S_y\) likewise. Then
\[
S_x\cap S_y=\varnothing. \tag{2}
\]
Indeed, if \(x,y\) share a face, insert \(xy\) directly. Otherwise a vertex in the intersection lets us route \(xy\) through two faces, meeting the graph only at that intermediate vertex. Replace a small disk about the vertex by a Möbius band. Join the two ports of the new edge by a properly embedded arc that cuts the band into a disk. In that disk redraw the old vertex and its star, with all its boundary attachments unchanged. This restores \(xy\) with just one crosscap.

In particular \(G\) is triangle-free: the third vertex of a triangle on \(xy\) would belong to both sets in (2).

**Contraction.** Now embed \(J=G/xy\) in a surface of Euler genus at most \(k\), and call the contracted vertex \(w\). Color its edge ends according as they came from \(x\) or \(y\). Call a corner at \(w\) **mixed** if its two edge ends have different colors. There must be at least six mixed corners.

To see this, if each color forms one interval in the cyclic order, split \(w\) inside its vertex disk. If there are four alternating intervals, first represent each interval by one port. Draw a chord between the two \(x\)-ports and a chord between the two \(y\)-ports, crossing once. Put \(x,y\) on their respective chords and join them in a sector next to the crossing. One crosscap removes the crossing. **After** removing it, thicken each of the four arms to accommodate its entire interval of edge ends. This realizes the required split. An empty color class merely requires restoring a leaf. These are all cyclic orders with fewer than six mixed corners.

Consequently each color occurs at least three times. Since \(G\) is triangle-free, contraction has not suppressed any parallel pair, so \(d(x),d(y)\ge4\). The edge was arbitrary, proving the minimum-degree assertion.

### 2. Counting the mixed corners

Keep both embeddings; they need not be related. Write
\[
A=N(x)\setminus\{y\},\qquad B=N(y)\setminus\{x\}.
\]
These sets partition \(U\). For \(a\in A\), call an edge \(az\ne ax\) **blocked at \(a\)** if it is not consecutive with \(ax\) in the cyclic order of the *deletion* embedding. If it is not blocked, the facial segment \(xaz\) shows that \(z\in S_x\). Use the same definition at \(b\in B\), relative to \(by\) and \(S_y\).

In the *contraction* embedding, take the cellular embeddings obtained by capping the boundary circles of the components’ regular neighborhoods. This preserves every local rotation. Let \(T\) count triangular faces, \(Q\) count mixed corners at \(w\) on quadrangular faces, and \(L\) count mixed corners at \(w\) on longer faces. Every triangle of \(J\) contains \(w\) and is mixed there, since otherwise it would already be a triangle of \(G\). Hence
\[
T+Q+L\ge6. \tag{3}
\]

The key comparison is
\[
2T+Q\ \le\ M,\qquad
M:=\sum_{v\in U}\min\{2,d(v)-3\}. \tag{4}
\]
Here is the count:

* A triangular face \(wab\), with \(a\in A,b\in B\), requires \(ab\) to be blocked **at both ends**. If it were unblocked at \(a\), then \(b\in S_x\), whereas \(by\) gives \(b\in S_y\), contradicting (2). The other end is symmetric.
* A quadrangular face \(wazbw\) with mixed corner at \(w\) requires \(az\) blocked at \(a\) **or** \(bz\) blocked at \(b\). Otherwise \(z\in S_x\cap S_y\).
* At each \(v\in U\), the two sides of \(wv\) in the contraction embedding exit along **distinct** edges at \(v\), since \(d(v)\ge4\). Thus at most two blocked choices can be counted there, with no choice counted twice. In the deletion embedding there are only \(d(v)-3\) blocked choices in total.

This proves (4).

Let \(f\) be the total number of faces of the capped embeddings, and put
\[
P=\sum_{F:\,|F|\ge5}(|F|-4).
\]
Then \(P\ge L\), even if facial boundaries repeat vertices. Indeed, facial walks have no immediate reversal, and \(J\) is simple. Successive visits to \(w\) on one facial walk are therefore at least three steps apart. A face of length \(\ell\ge5\) visits \(w\) at most \(\lfloor\ell/3\rfloor\le\ell-4\) times. Combining this with (3) and (4) gives
\[
2|E(J)|-4f=P-T\ \ge\ L-T\ \ge\ 6-M. \tag{5}
\]

Let \(t\le k\) be the sum of the Euler genera of the capped neighborhoods. The inequality \(t\le k\) holds also for disconnected graphs: cutting the ambient surface along their boundary circles and capping all resulting pieces cannot increase the sum of Euler genera. In reverse, joining pieces along boundary circles either takes a connected sum or adds two to the Euler genus of an already connected piece.

Write \(n=|V(G)|,\ m=|E(G)|\). The graph \(J\) has \(n-1\) vertices, \(m-1\) edges and \(c\) components. Thus \(f=m-n+2c-t\), and (5) becomes
\[
4k\ \ge\ 4t\ \ge\ 8c+8+(2m-4n)-M.
\]
Finally,
\[
2m-4n=\sum_v(d(v)-4),\qquad
M=|U|+|\{v\in U:d(v)\ge5\}|,\qquad
|U|=d(x)+d(y)-2.
\]
Substitution gives exactly (1). This proves the theorem.

### 3. A block bound for the original problem

Suppose \(G\) is a common obstruction, with \(N_k\) the smaller surface. Adding a tube to an \(N_k\)-embedding of an edge deletion restores the missing edge in \(N_{k+2}\). Hence the larger obstructed surface is necessarily \(N_{k+1}\), and
\[
r:=\operatorname{eg}(G)\in\{k+1,k+2\}.
\]

Let \(b\) be the number of edge-containing blocks of \(G\). Euler genus is additive over blocks, by the Stahl–Beineke theorem. In particular, an edge operation inside a block changes the total Euler genus by precisely the change in that block’s Euler genus. ([arxiv.org](https://arxiv.org/pdf/2002.00258))

* If \(r=k+2\), every edge operation in a block of Euler genus \(a\) lowers its Euler genus by at least two. Thus \(a\ge5\): for \(2\le a\le4\), the theorem just proved, applied with parameter \(a-2\), would embed the block in \(N_{a-1}\). Consequently \(k+2\ge5b\).
* If \(r=k+1\), every block has only orientable minimum-Euler-genus embeddings. Otherwise combining minimum embeddings of the blocks would embed \(G\) in \(N_{k+1}\). Each block therefore has even Euler genus \(a\), and every edge operation lowers it by at least one. This excludes \(a=0\). It also excludes \(a=2\): all proper minors of that block would have Euler genus at most one, so the theorem would embed the block in \(N_2\). Hence \(k+1\ge4b\).

In both cases,
\[
\boxed{\,b\le \left\lfloor (k+1)/4\right\rfloor.\,}
\]
Thus there is no common obstruction with smaller surface \(N_1\) or \(N_2\), and any common obstruction with smaller surface \(N_3,N_4,N_5\), or \(N_6\) must be 2-connected. The argument does not rule out a 2-connected graph for \(N_3,N_4\); that is the first pair left open.