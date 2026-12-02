```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Jackson's exact bound holds for every uniform t-fold blow-up of a strong oriented graph of minimum semidegree d when 2t>d, and an asymptotic (2-o(1))d cycle bound holds without regularity whenever d^4/(n^3 log n) tends to infinity.",
  "would_publish": false,
  "caveats": "The unrestricted exact conjecture remains open. The asymptotic result uses a November 2026 preprint; the blow-up result is independent of it.",
  "status_check": "open",
  "status_sources": [
    "Bill Jackson, Long paths and cycles in oriented graphs, DOI:10.1002/jgt.3190050204",
    "Allan Lo, Viresh Patel, Mehmet Akif Yıldız, Cycle Partitions in Dense Regular Digraphs and Oriented Graphs, arXiv:2309.11677, DOI:10.1017/fms.2025.28",
    "Xinyao Ren, Yisai Xue, Ai Yang, An asymptotic form of Thomassé's directed path conjecture, arXiv:2611.29486",
    "Bo Ning, Xiumin Wang, Counterexamples to two conjectures of Zhang on bipartite oriented graphs, DOI:10.1016/j.disc.2026.115464",
    "Dhruv Mubayi, Jacques Verstraëte, Erdős-Sós for digraphs, arXiv:2609.10987"
  ],
  "new_relative_to": "Ren–Xue–Yang's Theorem 1.2 gives a path under a minimum outdegree condition; the argument below gives a cycle with the same leading constant in a polynomial range of orders. The exact blow-up case has neither the regularity nor the density hypothesis of Lo–Patel–Yıldız's Theorem 1.3."
}
```

## Phase 1 — Status as of November 30, 2026

I found no proof or counterexample for the exact minimum-semidegree conjecture. I searched for Jackson’s statement using both *long directed cycle* and *circumference*, searched the titles of Jackson and Lo–Patel–Yıldız for follow-up papers, and checked recent arXiv results and the OpenAI mathematics manuscript index. The distinction between **minimum semidegree** and **diregularity** matters here: the Open Problem Garden statement asks about the former. ([openproblemgarden.org](https://www.openproblemgarden.org/op/long_directed_cycles_in_digraph_with_minimum_in_and_out_degree))

Three findings affect the attack:

- **There is a new path theorem to start from.** Ren, Xue and Yang, arXiv:2611.29486v1, submitted November 22, 2026, prove in Theorem 1.2 that minimum outdegree \(D\) alone forces a directed path of length \(2D-O(D\log\log D/\log D)\). Their theorem does not close the path. Below I give a way to reserve a return route without losing much outdegree. ([arxiv.org](https://arxiv.org/abs/2611.29486))
- **The dense regular case is stronger than just the Hamiltonicity statement.** Lo–Patel–Yıldız, Theorem 1.3, covers a sufficiently large \(d\)-regular oriented graph with at most \(n/(2d+1)\) disjoint cycles whenever \(d\ge\alpha n\) for fixed \(\alpha>0\). Thus one cycle has length at least \(2d+1\), even without \(n\le4d+1\). The theorem requires regularity. ([arxiv.org](https://arxiv.org/pdf/2309.11677))
- **The recent counterexamples and AI result concern different statements.** Ning and Wang disprove stronger bipartite bounds, including a proposed \(2(h+k)\) bound. Bipartite oriented graphs cannot disprove Jackson’s bound: at the end of a maximal directed path the \(d\) out-neighbours occur at distinct odd backward distances at least three, giving a cycle of length at least \(2d+2\). The GPT-6 Astra result in Mubayi–Verstraëte is about trees in Eulerian digraphs; their §8.3 explicitly distinguishes the cycle problem. ([eurekamag.com](https://eurekamag.com/research/111/280/111280035.php))

## Phase 2 — Two partial results

Write \(c(G)\) for the maximum length of a simple directed cycle. The first result gives the leading constant \(2\) for arbitrary orientations in a range that includes \(d=o(n)\). The second gives the **exact** conjectured bound on a class with no restriction on \(n/d\).

### 1. An asymptotic cycle bound from minimum outdegree alone

**Theorem 1.** Let \(G\) be an \(n\)-vertex oriented graph of minimum outdegree at least \(D\). Along any sequence for which
\[
\frac{D^4}{n^3\log n}\longrightarrow\infty,
\]
one has
\[
c(G)\ \ge\ 2D-
 O\!\left((Dn^3\log n)^{1/5}
       +\frac{D\log\log D}{\log D}\right)
 = (2-o(1))D .
\]
Neither strong connectivity nor a minimum indegree is required.

In particular, this gives an **exact case of Jackson’s conjecture** when the two degree minima differ by a fixed factor. Put \(d=\delta^0(G)\) and \(D=\max\{\delta^+(G),\delta^-(G)\}\). If \(D\ge(1+\eta)d\) for fixed \(\eta>0\), and \(D^4/(n^3\log n)\to\infty\), then, reversing all arcs if necessary, Theorem 1 gives \(c(G)>2d\) for all sufficiently large \(n\).

The key is to remove a strongly connected set \(S\) that meets both neighbourhoods of every remaining vertex. Then **every** path in the remainder can be closed through \(S\). We need not make \(S\) small in absolute size; we need to make its intersection with each prescribed out-neighbourhood small.

**Step 1: Extract a highly connected subgraph.** For an integer \(k\ge1\), set \(s=\lceil\sqrt{kn}\rceil\). If \(D\ge 3s+k\), there is an induced \(k\)-strong subgraph \(H\) with
\[
\delta^+(H)\ge D-2s.
\]
Here \(k\)-strong means having more than \(k\) vertices and remaining strong after deletion of fewer than \(k\) vertices.

To prove this, perform the following deletions on the current graph.

1. If a vertex has current outdegree less than \(D-2s\), delete it singly.
2. Otherwise, if the graph is not \(k\)-strong, partition it as \(A\cup Z\cup B\), where \(A,B\ne\varnothing\), \(|Z|<k\), and there is no arc from \(B\) to \(A\). Delete the whole block \(A\), retaining \(Z\cup B\).

At a block deletion, at most \(k|A|\) arcs go from retained vertices into \(A\): only \(Z\) can send them. Over the whole process there are at most \(kn\) such arcs. If there were \(s\) single deletions, each of the first \(s\) singly deleted vertices would have lost more than \(2s\) out-neighbours, fewer than \(s\) of them to earlier single deletions. Their distinct tails would therefore account for more than \(s^2\ge kn\) arcs into previously deleted blocks. This is impossible.

The process cannot run out of vertices. Immediately after a block deletion it retains a vertex of \(B\) and all its at least \(D-2s\) current out-neighbours; fewer than \(s\) single deletions can follow. The order thus stays above \(k\), so whenever the graph is not \(k\)-strong the indicated separation exists. This proves the extraction claim.

**Step 2: Reserve return routes.** Put \(a=D-2s\). For each \(v\in H\), fix a set \(F_v\) of exactly \(a\) out-neighbours in \(H\). There exists \(S\subseteq V(H)\) such that \(H[S]\) is strong, both neighbourhoods of every vertex outside \(S\) meet \(S\), and simultaneously for every \(v\),
\[
|F_v\cap S|
 = O\!\left(\frac{n\log n}{k}+\frac{Dn\log n}{k^2}\right). \tag{1}
\]

First choose a set \(U\) of at most \(r=\lceil3n\log n/k\rceil\) vertices meeting every in- and out-neighbourhood. Indeed, \(r\) independent uniform draws in \(H\) miss any one of these sets with probability at most \(e^{-rk/n}\), since \(H\) has minimum semidegree at least \(k\).

Fix \(u_0\in U\). For each other \(u\in U\), choose a path in each direction between \(u_0\) and \(u\). Use a direct arc if present. Otherwise, directed Menger gives \(k\) internally vertex-disjoint paths; at least half have at most \(L=\lceil2n/k\rceil\) internal vertices, since their interiors are disjoint. Choose uniformly from those short paths, independently for each ordered pair of terminals. Thus a fixed vertex is internal to any one chosen path with probability at most \(2/k\). This use of short paths from a Menger family is also present in Kühn–Osthus–Young’s proof of their complete-subdivision theorem. ([web.mat.bham.ac.uk](https://web.mat.bham.ac.uk/D.Osthus/digraphs1.pdf))

Let \(S\) be the union of \(U\) and the chosen paths. It is strong, and \(U\) already gives the neighbourhood property. For a fixed \(F_v\), let \(X\) count its occurrences in path interiors, with multiplicity. Then \(X\) is a sum of independent variables in \([0,L]\) with \(\mathbb E X\le 4ra/k\). By \(e^{x/L}\le1+(e-1)x/L\) on this interval and exponential Markov,
\[
\Pr\!\left(X>(e-1)\,4ra/k+3L\log n\right)\le n^{-3}.
\]
Taking a union bound over \(v\) and adding at most \(r\) vertices from \(U\) proves (1).

**Step 3: Close the path.** Choose
\[
k=\left\lceil (D^2n(\log n)^2)^{1/5}\right\rceil,\qquad
E=(Dn^3\log n)^{1/5}.
\]
The hypothesis gives \(E=o(D)\), \(k=o(D)\), and \(s=O(E)\), so Step 1 applies. Both terms in (1) are \(O(E)\): the second is so by the choice of \(k\), and the first is no larger since \(k\le D\). In particular \(S\ne V(H)\), as otherwise \(|F_v\cap S|=a\) would contradict (1). Every remaining vertex retains at least \(b=D-O(E)\) out-neighbours.

Apply Ren–Xue–Yang’s Theorem 1.2 in \(H-S\) with this integer lower bound \(b\). It gives a path \(P\) of length at least \(2b-O(b\log\log b/\log b)\). The last vertex of \(P\) sends an arc into \(U\), and its first vertex receives an arc from \(U\). Join those two attachment vertices in \(H[S]\), using a zero-length path if they coincide. The resulting cycle is simple because the entire return route is disjoint from \(P\) internally. Substitution of \(b=D-O(E)\) proves Theorem 1. ([arxiv.org](https://arxiv.org/html/2611.29486v1))

### 2. The exact bound for uniform blow-ups

For a digraph \(G\), let \(G^{(t)}\) replace each vertex by \(t\) independent copies and each arc by all \(t^2\) arcs in its direction.

**Theorem 2.** If \(G\) is strong and oriented, \(\delta^0(G)=d\ge1\), and \(2t>d\), then
\[
c(G^{(t)})\ge 2td+1.
\]
Since \(\delta^0(G^{(t)})=td\), this is Jackson’s exact bound. The proof rests on a restriction on what can lie outside a longest cycle in a counterexample.

**Two-cycle lemma.** If \(\delta^0(G)\ge d\) and \(C\) is a longest cycle of length \(c\le2d\), then \(G-V(C)\) contains a cycle of length \(h\) with
\[
c+h\ge 2d+4. \tag{2}
\]

**Proof.** The last vertex of a longest path sends its \(d\) out-arcs back onto that path, but not to its immediate predecessor. Hence \(c\ge d+2\). Also \(|G|\ge2d+1\), so \(H=G-V(C)\) is nonempty.

Let \(Q\) be a longest path of \(H\), on \(q\) vertices, from \(x\) to \(y\). Write \(A=N_C^-(x)\), \(B=N_C^+(y)\), and let \(A+i\) denote the shift by \(i\) successors on \(C\). If \(A,B\ne\varnothing\), then
\[
 B\cap\bigcup_{i=1}^{q}(A+i)=\varnothing,\qquad
 c\ge |A|+|B|+q-1. \tag{3}
\]
Indeed, a forward gap of at most \(q\) arcs from \(A\) to \(B\) could be replaced by the \(q+1\) arcs through \(Q\), giving a longer cycle. This includes a full turn if the attachments coincide. The inequality follows because successive shifts of a nonempty set enlarge their union by at least one at each step until they cover the circle.

If \(H\) is acyclic, \(x\) has no in-neighbour in \(H\) and \(y\) no out-neighbour there, by maximality of \(Q\). Thus (3) forces \(q=1\), \(c=2d\), and \(A,B\) partition \(C\) into two \(d\)-sets, since \(x=y\). But then \(A+1\) cannot avoid \(B\): a nonempty proper subset of a cycle is not closed under successor.

Now take \(h=c(H)\ge3\). If \(h\ge d+2\), (2) follows from \(c\ge d+2\). Otherwise all \(H\)-in-neighbours of \(x\) lie on \(Q\), and each closes a cycle of length between \(3\) and \(h\), of a different length for each neighbour. Therefore \(d_H^-(x)\le h-2\), and likewise \(d_H^+(y)\le h-2\). Both \(A\) and \(B\) have size at least \(d-h+2\ge1\). By (3),
\[
c+h\ge 2d+3+(q-h)\ge 2d+3. \tag{4}
\]

It remains to exclude equality \(c+h=2d+3\). It forces \(q=h\). Every rotation of an \(h\)-cycle in \(H\), opened into a path, is now a longest path. Equality in (4) forces the first vertex of each rotation to have \(H\)-indegree \(h-2\), and the last to have \(H\)-outdegree \(h-2\). All these neighbours are on the \(h\)-cycle. Since the graph is oriented, \(2(h-2)\le h-1\), so \(h=3\) and \(c=2d\).

Write \(z^-,z^+\) for predecessor and successor on this triangle, and \(A_z=N_C^-(z)\), \(B_z=N_C^+(z)\). Put \(m=d-1\). Applying (3) to \(z,z^+,z^-\) shows that \(A_z,B_{z^-}\) both have size \(m\), and that the first three shifts of \(A_z\) have union of size exactly \(m+2\). Thus \(A_z\) is a single interval: if it had two or more runs, the second shift would already add at least two vertices, and the third would add another unless the circle were full. In cyclic coordinates, for some \(s_z\),
\[
A_z=[s_z,s_z+m-1],\qquad B_{z^-}=[s_z-m+1,s_z].
\]
The second interval is the complement of the three shifts. Now use the two-vertex path \(z^+,z^-\). Its forbidden shifts require \(B_{z^-}\) to lie in the complement of \((A_{z^+}+1)\cup(A_{z^+}+2)\), an interval of length \(m+1\) ending at \(s_{z^+}\). Hence \(s_{z^+}\) is either \(s_z\) or \(s_z+1\). But \(s_{z^+}\in B_z\), whereas \(B_z\) avoids both \(A_z\) (no opposite arcs) and \(A_z+1\) (no insertion of \(z\) into \(C\)). This contradiction proves (2). ∎

**Proof of Theorem 2.** If \(c(G)\ge2d+1\), then \(t\) turns around such a cycle lift to a simple cycle in the blow-up by using different copies on each turn. Otherwise take the two disjoint cycles from (2). Strong connectivity gives a path from the first cycle to the second and a path back, each with interior outside both cycles. Join their endpoints along the cycles, using a zero-length segment when the entry and exit coincide. This gives a closed walk \(W\) visiting each vertex on the two cycles at most once and every other vertex at most twice, counting visits cyclically. It has length at least three because \(G\) is oriented.

Insert \(t-1\) full turns around each of the two cycles into \(W\). In the case under consideration \(d\ge2\), so \(2t>d\) implies \(t\ge2\). No vertex is now used more than \(t\) times. The walk therefore lifts to a **single simple cycle** of \(G^{(t)}\), of length at least
\[
(t-1)(2d+4)+3
=2td+4t-2d-1
\ge 2td+1.
\]
This proves the exact bound. ∎

The remaining gap is concrete: in the original graph, the two connecting paths in the last proof may intersect, and there is no second copy in which to route that intersection. The two-cycle lemma forces substantial length outside a longest cycle, but does not by itself put that length on the same simple cycle.