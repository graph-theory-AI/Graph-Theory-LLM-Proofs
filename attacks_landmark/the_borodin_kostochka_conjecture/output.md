```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The general conjecture remains open; I prove it for diamond-free graphs excluding an induced K5 with a three-edge pendant path, strictly extending two cases established in 2026.",
  "would_publish": true,
  "caveats": "This is a hereditary-class result for ordinary coloring, not a reduction of the unrestricted degree threshold below 750.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Lizhong Chen, The Borodin--Kostochka inequality from degree 750, arXiv:2611.05423v3, Theorem 1.1",
    "Feng Liu, Shuang Sun, Yan Wang, Jiasheng Zeng, On the Borodin--Kostochka conjecture for graphs with large maximum degree, arXiv:2603.16670v3, Theorem 1.3",
    "Uttam K. Gupta, Dinabandhu Pradhan, Rashmi Rekha Swain, Coloring (P6,C4)-free graphs with Δ−1 colors, arXiv:2607.12367",
    "Alireza Fiujlaali, The Borodin--Kostochka Conjecture for Two Classes of Diamond-Free Graphs, arXiv:2610.40279, Theorems 1.1–1.2"
  ],
  "new_relative_to": "Fiujlaali's Theorem 1.1 excludes, in addition to the diamond, either a K4 with a two-edge pendant path or a K5 with one pendant edge. The single exclusion here is weaker than either: a K5 with a three-edge pendant path."
}
```

## Phase 1 — Status as of November 30, 2026

**The strongest unrestricted result I found is \(\Delta\ge750\), not \(\Delta\ge9\).** The May 11 revision by Liu, Sun, Wang and Zeng gives \(\Delta\ge5.3\times10^6\) in Theorem 1.3. Lizhong Chen’s November 23 revision gives \(\Delta\ge750\) in Theorem 1.1. Chen credits GPT-6 Astra for assistance with estimates, code, and local arguments. I checked the theorem and its scope in the manuscript; I have not independently rerun its numerical certificates. ([arxiv.org](https://arxiv.org/abs/2603.16670))

There are also advances at the conjectured threshold. Gupta, Pradhan and Swain cover all \((P_6,C_4)\)-free graphs, removing the third forbidden graph from the result in the supplied review. Fiujlaali’s Theorem 1.1 covers two classes of diamond-free graphs; it is the starting point below. I searched for later proofs and counterexamples citing the degree bounds and the degree-nine structural work, and checked the OpenAI mathematics repository’s result index. I found no general resolution. ([arxiv.org](https://arxiv.org/abs/2607.12367))

## Phase 2 — A larger diamond-free case

Let \(T_s\) be obtained from a clique \(Q=K_s\) by adding three vertices \(x,y,z\) and exactly the edges \(qx,xy,yz\), where \(q\in Q\). Call this a **three-edge tail on \(Q\)**. All forbidden subgraphs below are induced.

**Theorem.** Let \(G\) be a finite simple diamond-free graph of maximum degree \(k\ge7\), and put \(s=\lfloor(k+1)/2\rfloor\). If
\[
\chi(G)>\max\{\omega(G),k-1\},
\]
then \(G\) contains \(T_s\). For \(k\ge13\), it also contains \(T_{k-4}\).

In particular, **Borodin–Kostochka holds for \((\mathrm{diamond},T_5)\)-free graphs**. This strictly extends both cases of Fiujlaali’s Theorem 1.1: \(T_5\) contains both of his forbidden graphs, whereas a \(K_5\) with a two-edge pendant path contains both of them and is \(T_5\)-free. Taking the disjoint union of this witness with \(K_{1,9}\) gives strict containment even at maximum degree nine. ([arxiv.org](https://arxiv.org/abs/2610.40279))

### 1. When a clique has no tail

Work first in any noncomplete vertex-critical diamond-free graph \(H\). Write \(h=\chi(H)\). Then \(\omega(H)<h\), since a proper \(h\)-clique would violate vertex-criticality. Also \(H\) is connected and has no cut vertex: colorings of the pieces at a cut vertex with \(h-1\) colors could be permuted to agree there. Finally, \(H\) has no vertex whose neighborhood is a clique. Such a vertex would have degree at most \(\omega(H)-1\le h-2\), so a coloring after its deletion would extend.

**Tail lemma.** Let \(Q\) be a clique of order at least three in \(H\), and suppose at most one vertex outside \(Q\) is adjacent to all of \(Q\). If there is no three-edge tail on \(Q\), then the vertices with no neighbor in \(Q\), outside \(Q\), form an independent set.

**Proof.** Partition the vertices outside \(Q\) into \(U,X,W\), according as they see all, exactly one, or none of \(Q\). These are all the possibilities: two neighbors and a nonneighbor in \(Q\) would induce a diamond with the outside vertex. Also \(U\) is anticomplete to \(X\): an edge \(ux\) between them would give a diamond with the neighbor of \(x\) in \(Q\) and any other vertex of \(Q\).

Let \(D\) be a component of \(H[W]\). Some \(x\in X\) has a neighbor in \(D\); otherwise deleting \(U\), which has size at most one, separates \(D\) from \(Q\). Moreover, **every** \(x\in X\) with a neighbor in \(D\) is adjacent to all of \(D\). Otherwise connectedness gives an edge \(yz\) of \(D\) with \(xy\in E(H)\) and \(xz\notin E(H)\). Then \(Q,x,y,z\) induce the forbidden tail.

It follows that \(D\) is a clique: it is a connected subgraph induced inside \(N(x)\), and an induced \(P_3\) in \(N(x)\) would give a diamond. Suppose \(|D|\ge2\), and let \(S\) be its neighbors in \(X\). Since \(S\) is complete to \(D\), two nonadjacent vertices of \(S\) would give a diamond with an edge of \(D\). Thus \(D\cup S\) is a clique.

If \(U=\{u\}\), then \(u\) sees at most one vertex of \(D\): two such neighbors, together with \(u\) and any \(x\in S\), would induce a diamond because \(ux\notin E(H)\). Consequently some \(w\in D\) has no neighbor in \(U\), whether \(U\) is empty or not. Its entire neighborhood is \((D\setminus\{w\})\cup S\), a clique. This contradicts criticality. Hence every component of \(H[W]\) is a singleton. \(\square\)

### 2. A tail on all but one vertex of a maximal clique

Let \(C=\{q_1,\ldots,q_r\}\) be **any maximal clique** of \(H\), with \(r\ge4\). I claim that some \(C\setminus\{q_i\}\) has a three-edge tail.

Every vertex outside \(C\) has at most one neighbor in \(C\), by maximality and diamond-freeness. Let \(R_i\) be the vertices whose unique neighbor there is \(q_i\), and let \(Z\) be the vertices missing \(C\). For \(Q_i=C\setminus\{q_i\}\), the only outside vertex complete to \(Q_i\) is \(q_i\), and the vertices missing \(Q_i\) are exactly \(R_i\cup Z\).

If none of the \(Q_i\) had a tail, the tail lemma would make **every \(R_i\cup Z\) independent**. Any vertex of \(Z\) would then be isolated, so \(Z=\varnothing\). But now \(H\) is \(r\)-colorable: give \(q_i\) color \(i\), and give all of \(R_i\) color \(i+1\), cyclically modulo \(r\). This contradicts \(\chi(H)>\omega(H)\ge r\), proving the claim.

### 3. Forcing the full clique size at the threshold

Suppose \(G\) violates the inequality in the theorem. By Brooks’ theorem, \(\chi(G)=k>\omega(G)\). Take a vertex-critical induced subgraph \(H\) with \(\chi(H)=k\). Again by Brooks, \(\Delta(H)=k\). If \(\omega(H)\ge s+1\), Section 2 already gives a tail on a clique of size at least \(s\); keep \(s\) clique vertices including the attachment vertex. It remains to treat \(\omega(H)\le s\). ([arxiv.org](https://arxiv.org/html/2603.16670v3))

Set \(a=s-1\) and \(b=k-s\), so \(a+b=k-1\) and both are at least three. Use the Lovász degree partition
\[
V(H)=A\mathbin{\dot\cup}B,\qquad
\Delta(H[A])\le a,\qquad \Delta(H[B])\le b.
\]
For completeness, minimize \(e(A)+e(B)-a|A|-b|B|\), where \(e(A)\) and \(e(B)\) count internal edges. A vertex with at least \(a+1\) neighbors in \(A\) and lying in \(A\) has at most \(b\) neighbors in \(B\); moving it to \(B\) strictly lowers the objective. The other side is symmetric. ([arxiv.org](https://arxiv.org/pdf/1305.3526))

The two parts cannot be \(a\)- and \(b\)-colorable respectively, since disjoint palettes would give \(k-1\) colors. By Brooks, one part therefore has a clique component \(Q\) of size one more than its degree bound. This size is at least \(s\), and \(\omega(H)\le s\), so \(|Q|=s\). In particular \(Q\) is maximum, and the opposite part has maximum degree at most \(k-s\). ([arxiv.org](https://arxiv.org/html/2603.16670v3))

Suppose \(Q\) has no three-edge tail. By the tail lemma, the set \(W\) of vertices missing \(Q\) is independent. Color \(Q\) distinctly, and give all of \(W\) one of the colors used on \(Q\). Every remaining vertex has exactly one neighbor in \(Q\), and **all remaining vertices lie in the opposite part**, because \(Q\) is a component of its part. Color them greedily. At any step a vertex sees at most two colors on \(Q\cup W\) and at most \(k-s\) colors on previously colored remaining vertices. Since \(s\ge4\),
\[
2+(k-s)\le k-2.
\]
A palette of \(k-1\) colors therefore suffices, a contradiction. This proves the assertion about \(T_s\).

Finally, when \(k\ge13\), Cranston and Rabern’s *Graphs with \(\chi=\Delta\) have big cliques*, Theorem 1, gives \(\omega(H)\ge k-3\). Section 2 puts a three-edge tail on all but one vertex of a maximum clique of \(H\), yielding \(T_{k-4}\). \(\square\) ([arxiv.org](https://arxiv.org/pdf/1305.3526))

The remaining gap is specific: diamond-freeness makes the attachments to a clique fall into the three sets \(U,X,W\), and excluding the tail forces \(W\) to be independent in the key case. Neither restriction is available in a general degree-nine counterexample.