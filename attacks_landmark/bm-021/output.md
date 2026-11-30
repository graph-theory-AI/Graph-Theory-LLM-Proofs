```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The general polynomial-time question remains open, but for a cubic bipartite graph I obtain a linear-time algorithm at a supplied edge st of the given cycle whenever deleting s and t leaves a Pfaffian graph.",
  "would_publish": false,
  "caveats": "The new criterion does not cover arbitrary cubic graphs. The general subexponential bound uses recent counting preprints; I did not independently audit their formalizations.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Argyrios Deligkas, George B. Mertzios, Paul G. Spirakis, Viktor Zamaraev, Exact and Approximate Algorithms for Computing a Second Hamiltonian Cycle, arXiv:2004.06036, DOI 10.4230/LIPIcs.MFCS.2020.27",
    "Andreas Björklund, Petteri Kaski, Jesper Nederlof, Another Hamiltonian Cycle in Bipartite Pfaffian Graphs, arXiv:2308.01574, DOI 10.4230/LIPIcs.ICALP.2024.26",
    "Vaibhav Tulsyan, Counting Hamiltonian cycles in sparse graphs in subexponential time, assuming the new #SAT algorithms, hexagon:2610.00672v1 (no DOI assigned)",
    "OpenAI, The Exponential Time Hypothesis is False, OpenAI Math preprint, October 25, 2026 revision, formalization record 378",
    "Noam Mazor, Rafael Pass, Counting from Geographic Information Retrieval: An Elementary Refutation of ETH, ECCC TR26-347"
  ],
  "new_relative_to": "Björklund–Kaski–Nederlof, ICALP 2024, Theorems 1 and 3: for cubic bipartite input, both linear-time search and the linear bound on anchored lollipop rotations extend from Pfaffian G to Pfaffian G−{s,t}, where st is the anchor."
}
```

## Phase 1 — Status as of November 30, 2026

**I found a subexponential advance, but no polynomial-time algorithm or disproof for general cubic graphs.** I searched for “second” and “another Hamiltonian cycle,” `SMITH`, Chrobak–Poljak, Thomason’s lollipop algorithm, and follow-ups citing Deligkas–Mertzios–Spirakis–Zamaraev and Björklund–Kaski–Nederlof. I also checked recent sparse-Hamiltonicity and AI-produced counting results. Two superficially close hits do not resolve this problem: the November 4 preprint of Liu, Liu and Ning concerns degrees \(r\ge17\), and OpenAI’s September Barnette manuscript explicitly does not claim a polynomial-time construction. ([arxiv.org](https://arxiv.org/abs/2611.06985))

The precise 2020 bound was \(O(n2^{0.299862744n})\) time and linear space. Also, before the review date, Björklund, Kaski and Nederlof had already proved linear-time search for bipartite Pfaffian graphs of minimum degree three, and at most \(n\) lollipop steps for cubic bipartite Pfaffian graphs. The latter result is the starting point for Phase 2. ([drops.dagstuhl.de](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2020.27))

**What changed after the review.** Tulsyan’s October 31 AI-assisted preprint, Theorem 1.2 and Corollary 1.4, reports deterministic sparse Hamilton-cycle counting and search in \(2^{O(n/\sqrt{\log n})}\) time for \(m=O(n)\), building on the new \(\#\)SAT work. The manuscript states its dependencies and reports Lean verification. Applying its search algorithm to \(G-e\) for each \(e\) in the supplied cycle \(H\) gives the same asymptotic bound for a *second* cycle: every cycle different from \(H\) omits some edge of \(H\). This last reduction was already noted in the 2020 paper. ([hexagonmath.org](https://hexagonmath.org/2610.00672v1))

There is also a short way to get this consequence **in polynomial space**, without relying on the exact Hamilton-cycle counter. Fix \(e_0\in H\). Use one bit per edge to select a 2-factor containing \(e_0\), and one bit per vertex, constant across each selected edge, with one root bit fixed. A selected 2-factor with \(c\) components contributes \(2^{c-1}\) assignments. Thus the model count modulo two counts exactly the Hamilton cycles through \(e_0\), modulo two. In a cubic graph all these conditions have a 3-CNF encoding with \(O(n)\) variables and clauses. This is the Cut&Count identity in Tulsyan’s Lemma 10.1. ([hexagonmath.org](https://hexagonmath.org/pdf/2610.00672v1))

To extract a witness, subtract the one contribution of \(H\) whenever it agrees with the edge bits fixed so far. The initial parity is odd by Smith’s theorem. Fix the remaining edge bits successively, each time taking the branch of odd parity; the final edge set is a Hamilton cycle other than \(H\). The sparse-input main theorem of OpenAI’s October 25 manuscript gives \(2^{O(n/\sqrt{\log n})}\) time and polynomial space for these calls; its formalization record distinguishes the slightly weaker exponent formalized there from the sharper manuscript bound. Independently, Mazor and Pass, Corollary 11, give a clause-count bound sufficient for \(2^{\varepsilon n}\operatorname{poly}(n)\) time for every fixed \(\varepsilon>0\). None of these bounds is polynomial. ([drops.dagstuhl.de](https://drops.dagstuhl.de/storage/00lipics/lipics-vol170-mfcs2020/LIPIcs.MFCS.2020.27/LIPIcs.MFCS.2020.27.pdf))

## Phase 2 — Deleting the endpoints of the anchor suffices

**Theorem.** Let \(G\) be a finite simple cubic bipartite graph, \(H\) a supplied Hamilton cycle, and \(st\in E(H)\). If
\[
K=G-\{s,t\}
\]
is Pfaffian, a second Hamilton cycle can be found in \(O(n)\) time. It retains **both** edges of \(H\) incident with \(s\). No Pfaffian orientation need be supplied. If only the existence of a qualifying edge of \(H\) is promised, the running time is \(O(n^2)\).

The point of deleting the endpoints is that every unwanted cycle produced by the algorithm would already be *central in \(K\)*: deleting its vertices from \(K\) would leave a perfect matching. No orientation constraint on a cycle passing through \(s\) or \(t\) is needed. This localizes the Pfaffian argument of Björklund–Kaski–Nederlof, whose theorem assumes that \(G\) itself is Pfaffian. ([drops.dagstuhl.de](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.26/LIPIcs.ICALP.2024.26.pdf))

### The switch

Write the given cycle in the order
\[
s,r_1,\ell_1,r_2,\ell_2,\ldots,r_k,\ell_k,t,s.
\]
Thus \(s,\ell_1,\ldots,\ell_k\) are in one part and \(r_1,\ldots,r_k,t\) in the other. Let \(P\) be the displayed spanning path of \(K\), from \(r_1\) to \(\ell_k\), and let \(P^+=P+\ell_k t\).

Take a Pfaffian orientation of \(K\) normalized so that every edge of \(P\) points forward. Such normalization is possible: reversing every edge incident with a vertex preserves the parity of the number of forward edges on every cycle, and vertex reversals can prescribe all orientations on a path. A linear-time construction from \(P\) is given below.

For each \(x\in X=\{\ell_1,\ldots,\ell_k\}\), let \(xr\) be its unique edge outside \(H\). Associate to it an edge \(yr\) of \(P^+\) as follows:

* If \(r=r_1\) or \(r=t\), take the unique edge of \(P^+\) at that endpoint.
* Otherwise, take the edge of \(P^+\) at \(r\) having the **same direction at \(r\)** as \(xr\). There is exactly one: one path edge enters \(r\) and the other leaves it.

Set \(f(x)=y\). This is a map \(X\to X\) with no fixed point. Find a directed cycle of \(f\). For every \(x\) on that cycle, simultaneously insert \(xr\) and remove \(f(x)r\) from \(P^+\).

At each participating left vertex one edge is gained and one lost. The right endpoints of the inserted chords are distinct because the chords form a matching. Thus the new spanning subgraph consists of an \(r_1\)-to-\(t\) path and possibly some disjoint cycles. Every internal right vertex still has one selected edge entering and one leaving.

Suppose there is an extra cycle \(C\). It lies in \(K\). Moreover, \(K-V(C)\) has a perfect matching: take alternate edges on each of the other cycle components, and match the path component after deleting its endpoint \(t\). The latter path has even order because before deletion both its endpoints were in the right part.

Now traverse \(C\). At each right vertex its two edges contribute either **zero or two** edges oriented along the traversal. These pairs partition \(E(C)\), so \(C\) is evenly oriented. But \(C\) is central in \(K\), and a Pfaffian orientation must orient every central even cycle oddly. This contradiction proves that the switch produced a spanning path. Closing it with \(ts\) and \(sr_1\) gives the required cycle, different from \(H\) because at least one chord was inserted.

### Finding the normalized orientation in linear time

For polynomial time alone, one could use the general bipartite Pfaffian algorithm. The following construction gives the claimed linear bound under the promise, exploiting the supplied **path**, which need not close to a cycle in \(K\). ([annals.math.princeton.edu](https://annals.math.princeton.edu/1999/150-3/p05))

Contract the matching \(M=\{r_i\ell_i:1\le i\le k\}\) to indices \(1,\ldots,k\). Represent every nonmatching edge \(\ell_i r_j\) by an auxiliary arc \(i\to j\). Assign it bit \(0\) if the desired orientation is \(\ell_i\to r_j\), and bit \(1\) otherwise. The backbone arcs \(i\to i+1\) have bit \(0\).

In a normalized Pfaffian orientation, **every directed simple cycle of the auxiliary graph has bit sum \(1\) modulo two**. Indeed, it lifts to an \(M\)-alternating cycle, central because the unused matching pairs match its complement. Traversing the lift, each matching edge contributes one forward edge and each nonmatching edge contributes one minus its bit. In particular, every backward arc has bit \(1\), by closing it along the backbone.

For a forward shortcut \(i\to j\), \(j>i+1\), look for a return path from \(j\) to \(i\) using only backbone and backward arcs. Omitting other forward shortcuts does not change reachability: each can be replaced by backbone arcs. If there is a return path, let \(h\) be its minimum possible number of backward arcs. A minimizing path can be taken simple. Closing it by the shortcut forces
\[
b_{ij}=1+h\pmod 2.
\]
If there is no return path, the shortcut lies on no directed cycle. Its underlying edge lies in no perfect matching, since the symmetric difference of such a matching with \(M\) would supply a directed cycle using the shortcut. It therefore lies on no central cycle, and its bit can be chosen arbitrarily. This proves correctness: the computed bits agree with a normalized Pfaffian orientation on every edge that can matter.

To compute all the \(h\)'s in linear total time, form the suffix minima
\[
p(v)=\min\bigl(\{v\}\cup\{b:\ a\to b\text{ is backward and }a\ge v\}\bigr).
\]
The indices reachable from \(j\) with at most \(h\) backward arcs form exactly the interval \([p^h(j),k]\), by induction using the backbone. The parent pointers \(v\mapsto p(v)\), with fixed points as roots, form a forest. Since \(p\) is nondecreasing, depths \(d(v)\) are nondecreasing in index within each tree.

If the root of \(j\) exceeds \(i\), there is no return path. Otherwise \(i,j\) are in the same tree. Let \(a\) be the ancestor of \(j\) at depth \(d(i)\). The first iterate of \(p\) that reaches an index at most \(i\) is then given by
\[
h=d(j)-d(i)+\mathbf 1_{\{a>i\}}.
\]
Indeed, every ancestor at greater depth has index greater than \(i\), and if \(a>i\), its parent has index less than \(i\). Batch the shortcut queries by \(j\): during a depth-first traversal of the forest, \(a\) is read directly from the current ancestor stack at position \(d(i)\). The construction and the switch both take \(O(n)\) time. For an unspecified anchor, try all edges of \(H\) and check each output for connectivity and difference from \(H\); no Pfaffian recognition test is required.

### The lollipop bound also localizes

In the cubic case the same switch description bounds the actual number of Thomason rotations, not just the running time of a different search algorithm. Start with the anchored path \(t,s,P\), whose free end is \(x_0=\ell_k\). Follow the orbit of \(x_0\) under \(f\), making one switch at a time. If the chord at the current free end goes to \(t\), close the cycle immediately. Otherwise switching \(xr\) for \(f(x)r\) moves the free end from \(x\) to \(f(x)\).

The reason each such move is a legal path rotation is worth checking. Inside \(K\), the degree pattern is that of a path from \(r_1\) to the new free end, possibly with disjoint cycles. The path has even order, and all internal right vertices remain balanced in the orientation. The same central-cycle contradiction as above rules out every disjoint cycle. Thus the switch really does leave a spanning path.

If the orbit repeats before closure at \(t\), it has a stem of length \(d\) followed by a cycle of length \(q\). After the first repeat, undo the \(d\) stem switches in reverse order, leaving the \(q\) cycle switches in place. Each undo again moves the free end and preserves the path by the same argument. There is no immediate backtrack at the turn: the last cycle switch and the last stem switch use different chords and different right vertices. Since a cubic free end has only one nonbacktracking continuation unless it can close, these moves are precisely the lollipop rotations up to closure. The end returns to \(x_0\), where \(x_0t\) closes a different Hamilton cycle. There are at most
\[
2d+q\le 2k=n-2
\]
rotations; earlier closure only shortens the run.

### Scope and remaining gap

The criterion strictly weakens global Pfaffianity. If \(G\) is Pfaffian, its orientation restricts to a Pfaffian orientation of \(G-\{s,t\}\): extend any complementary perfect matching there by \(st\). The converse fails already for \(K_{3,3}\), where deleting the endpoints of any edge leaves a 4-cycle. To see the failure directly, fix two vertices on the left of \(K_{3,3}\). The three 4-cycles using them are central. Relative to the all-left-to-right orientation, each would require an odd number of edge reversals, but summing the three requirements counts every participating edge twice.

In particular, the algorithm covers **every cubic bipartite graph that becomes planar on deleting one vertex**: take that vertex as \(s\) and either Hamilton-cycle neighbor as \(t\); the remainder is planar and hence Pfaffian. This is the new polynomial-time case, independent of the recent counting preprints. Without the local Pfaffian hypothesis, the switch still gives the correct degrees, but the extra evenly oriented cycle is no longer a contradiction. I have no argument eliminating those extra components on general cubic input. ([drops.dagstuhl.de](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.26/LIPIcs.ICALP.2024.26.pdf))