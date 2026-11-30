```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Every connected bipartite vertex-transitive graph of order 2p^a, with p prime and a ≥ 1, has a Hamilton cycle.",
  "would_publish": true,
  "caveats": "The proof uses the cyclic-layer lemma of a November 2026 preprint. It does not settle the nonbipartite case of order 2p^a or the general conjecture.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Bowen Li and Abhishek Methuku, A nearly linear bound for the Lovász conjecture, arXiv:2609.38135v2",
    "Jie Ma and Ziyuan Zhao, Linear circumference in vertex-transitive graphs, arXiv:2610.02053",
    "Jiyong Chen, Jianyu Ou, Yan-Li Qin, Binzhou Xia and Kai Yuan, Hamilton cycles in generalized dihedral Cayley graphs and digraphs, arXiv:1810.13311v3",
    "Hao Yu and Tianlei Zhou, On Hamilton cycles in quasiprimitive graphs of order 2pq, arXiv:2610.35976",
    "Farzad Maghsoudi, Dragan Marušič and Bobby Miraftab, Hamilton cycles in vertex-transitive graphs of prime-power order, arXiv:2611.13415",
    "Ning Su and Binzhou Xia, Almost all vertex-transitive graphs and digraphs are Cayley, arXiv:2611.23641"
  ],
  "new_relative_to": "Maghsoudi–Marušič–Miraftab prove Hamiltonicity for prime-power total order and give a lifting lemma for regular p-group layers. The argument below handles nonregular actions on up to p cyclically arranged blocks of prime-power size. In particular it extends the bipartite part of Marušič’s order-2p² theorem to arbitrary exponents."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no proof or disproof of Thomassen’s conjecture.** I searched for papers citing the circumference results in the review, recent work on Hamiltonicity at particular orders, and AI-assisted proofs, including the OpenAI mathematics manuscript index. The November prime-power paper still reports just the four known non-Hamiltonian examples on at least three vertices. ([arxiv.org](https://arxiv.org/html/2611.13415v1))

Two advances materially change the starting point:

- **General circumference is now known to be linear.** Li and Methuku, Theorem 1.2, obtained \(n^{1-o(1)}\), independently of a working draft by Bucić, Christoph, Pokrovskiy and Steiner. Ma and Zhao, Theorem 1.1, then obtained \(cn\) for an absolute \(c>0\), and \((1-d^{-1/100})n\) for sufficiently large degree \(d\). Neither bound forces a spanning cycle. ([arxiv.org](https://arxiv.org/html/2609.38135v2))
- **Prime-power orders are settled.** Maghsoudi, Marušič and Miraftab, Theorem 1.1, prove Hamiltonicity for every connected vertex-transitive graph of order \(p^a\ge3\). The authors disclose AI assistance with two lifting lemmas. One of these, Lemma 2.4, is the input to the proof below. ([arxiv.org](https://arxiv.org/html/2611.13415v1))

Other exact advances include generalized dihedral Cayley graphs and digraphs, and several quasiprimitive actions of degree \(2pq\). On the degree side, there is a posted Lean formalization of the AI-assisted Cayley-graph bound \(d\ge C(\log n)^{13}/\log\log n\); Bucić’s research page also announces a vertex-transitive extension in preparation. These results do not cover arbitrary sparse vertex-transitive graphs. ([arxiv.org](https://arxiv.org/html/1810.13311v3))

## Phase 2 — A mixed-order Hamiltonicity theorem

**Theorem.** Every connected bipartite vertex-transitive graph with \(p^a\) vertices in each part, where \(p\) is prime and \(a\ge1\), is Hamiltonian.

For odd \(p\) the total order is not a prime power. Marušič proved the order-\(2p^2\) case without assuming bipartiteness, and Alspach proved a prime-power-block result for metacirculants. The theorem here requires neither a metacirculant structure nor a group acting regularly on the two parts. I did not find the arbitrary-exponent bipartite statement in the literature searched. ([researchgate.net](https://www.researchgate.net/publication/222592972_Hamiltonian_cycles_in_vertex_symmetric_graphs_of_order_2P2))

I prove a slightly stronger statement. The key is to use **two different groups** in lifting a quotient cycle: one forces its lift to be connected, and a subgroup acts regularly on its fibers.

### Cyclic-block theorem

Let \(2\le r\le p\). Suppose a finite connected graph \(X\) admits a vertex-transitive automorphism group \(G\) preserving a partition
\[
V(X)=B_0\sqcup\cdots\sqcup B_{r-1},\qquad |B_i|=p^a.
\]
Suppose the blocks are independent and their quotient graph is the cycle \(C_r\) in the displayed order, interpreted as \(K_2\) when \(r=2\). If \(|V(X)|\ge3\), then \(X\) has a Hamilton cycle visiting the blocks in the order \(B_0,B_1,\ldots,B_{r-1}\) repeatedly.

The bipartite theorem is the case \(r=2\): the bipartition of a connected bipartite graph is preserved as an unordered partition, and vertex-transitivity makes the two parts equal in size.

**Lifting input.** Suppose a digraph \(Y\) has cyclically ordered layers \(L_0,\ldots,L_{m-1}\), all arcs go from \(L_i\) to \(L_{i+1}\), and every such interface has an arc. Suppose a \(p\)-group \(R\) of automorphisms acts regularly on each layer. Then every weak component meets every layer and is strongly connected. Indeed, the \(R\)-orbit of any arc is a perfect matching across its interface. Choosing that matching and one matching at every other interface puts the given arc on a directed cycle. If \(Y\) is weakly connected, it therefore has a directed Hamilton cycle by Maghsoudi–Marušič–Miraftab, Lemma 2.4: choosing an origin in each layer identifies its arcs with
\[
(g,i)\longrightarrow(gs,i+1),\qquad s\in S_i\subseteq R,
\]
which is exactly their cyclic-layer digraph. ([arxiv.org](https://arxiv.org/html/2611.13415v1))

**Proof of the cyclic-block theorem.** Induct on \(a\). For the induction only, allow the two opposite arcs of \(K_2\) as a directed cycle. Then \(a=0\) is immediate, including \(r=2\).

**1. Find a \(p\)-group transitive on each block.** Let \(K\) be the kernel of the action of \(G\) on the blocks. The setwise stabilizer \(G_{B_i}\) is transitive on \(B_i\). For \(r=2\) it equals \(K\). For \(r\ge3\), its index over \(K\) is at most two, since a vertex stabilizer in \(\operatorname{Aut}(C_r)\) has order two. Thus \(K\) has at most two equal-sized orbits on \(B_i\); since \(p\ge r\ge3\), the block has odd size and there can only be one.

Take a Sylow \(p\)-subgroup \(P\) of \(K\). For \(x\in B_i\), writing \(|H|_p\) for the \(p\)-part of a group order, we have
\[
|Px|=\frac{|P|}{|P_x|}
 \ \ge\ \frac{|K|_p}{|K_x|_p}=p^a.
\]
Hence the \(P\)-orbits are exactly the \(B_i\). Moreover \(G_0=N_G(P)\) is vertex-transitive: Sylow conjugacy in \(K\) gives \(G=K G_0\), so \(G_0\) is transitive on blocks, and it contains \(P\).

If \(P\) acts freely, orient the edges forward around the block cycle, keeping both directions for \(r=2\). The underlying graph is still \(X\). The lifting input with \(R=P\) proves the assertion. Assume henceforth that some \(P_x\ne1\).

**2. Construct the two groups for the lift.** Use the characteristic series \(1=Z_0<Z_1<\cdots<Z_\ell=P\) given by
\[
Z_{j+1}/Z_j=\{z\in Z(P/Z_j):z^p=1\}.
\]
It reaches \(P\) because every nontrivial finite \(p\)-group has a central element of order \(p\). Each factor is elementary abelian and is centralized by \(P\).

Choose the first \(j\) for which \(H_x:=Z_j\cap P_x\) is nontrivial for some \(x\). The groups \(H_x\) are conjugate under \(G_0\), and \(Z_{j-1}\cap P_x=1\) for every \(x\). The quotient map
\[
\pi:Z_j\longrightarrow Z_j/Z_{j-1}
\]
is therefore injective on each \(H_x\). Its image \(U_i=\pi(H_x)\) depends only on the block \(B_i\) containing \(x\): \(P\) is transitive on that block and acts trivially on the quotient. The \(r\) subspaces \(U_i\) all have the same dimension.

Set
\[
J=\langle H_x:x\in V(X)\rangle.
\]
Then \(1\ne J\trianglelefteq G_0\), \(J_x=H_x\), and \(\pi(J)=U_0+\cdots+U_{r-1}\).

The subspaces \(U_i\) have a **common complement** \(W\) in \(\pi(J)\). To see this, start with \(W=0\) and maintain \(W\cap U_i=0\) for all \(i\). Until \(W\) has the required dimension, all \(W+U_i\) are proper. At most \(p\) proper subspaces cannot cover a vector space over \(\mathbb F_p\): each has at most a \(1/p\) fraction of the vectors, and they all contain zero. Adjoining a vector outside their union extends \(W\) by one dimension.

Now take \(R=(\pi|_J)^{-1}(W)\). For every \(x\),
\[
R\cap J_x=1,\qquad R J_x=J.
\]
The first assertion uses injectivity on \(J_x\); the second uses \(W+\pi(J_x)=\pi(J)\) and \(\ker(\pi|_J)\le R\). Thus **\(R\) acts regularly on each \(J\)-orbit**. These orbits have size \(|R|=p^b\) with \(1\le b\le a\): they lie within the original blocks, and if they were singletons the nontrivial permutation group \(J\) would fix every vertex. Only \(J\), not its chosen subgroup \(R\), needs to be normal in \(G_0\).

**3. Lift a quotient Hamilton cycle.** The simple graph \(X/J\) on the \(J\)-orbits is connected and vertex-transitive under the induced action of \(G_0\). It has the same cyclic partition, now with \(p^{a-b}\) vertices per block. By induction, take its Hamilton cycle in forward block order, using the directed two-cycle convention if \(X/J=K_2\). Write its successive vertices as \(O_0,\ldots,O_{m-1}\).

On \(V(X)\) retain all arcs above \(O_i\to O_{i+1}\), with indices modulo \(m\), and call the resulting digraph \(Y\). Each interface is nonempty. The group \(R\) is regular on the layers \(O_i\), so each weak component meets \(O_0\). Also \(J\) preserves \(Y\) and is transitive on \(O_0\); consequently it is transitive on the weak components.

Suppose there were more than one component. A component stabilizer would lie in a maximal proper subgroup \(M<J\). Since \(J\) is a finite \(p\)-group, \(M\) is normal. All component stabilizers, being conjugate in \(J\), would therefore lie in this **same** \(M\). But \(H_x\) stabilizes the component containing \(x\), for every \(x\). This gives
\[
J=\langle H_x:x\in V(X)\rangle\le M,
\]
a contradiction. Hence \(Y\) is weakly connected. The lifting input now gives a directed Hamilton cycle in \(Y\), and its projection follows the prescribed cyclic block order. Since the original graph has at least three vertices, this is an undirected Hamilton cycle in \(X\). \(\square\)

### A separate bound on the number of possible exceptions

There is also a global counting consequence of the recent literature. Let \(e(n)\) be the number of **isomorphism classes** of connected non-Hamiltonian vertex-transitive graphs on \(n\) vertices. Then
\[
e(n)\le 2^{o(n)}.
\]

Indeed, let \(d_n\) be the maximum degree among these exceptions, or zero if there are none. The dense Hamiltonicity theorem of Christofides, Hladký and Máthé gives \(d_n=o(n)\). Su and Xia, Proposition 6.1, show that up to relabeling there are only \(2^{o(n)}\) partitions of ordered vertex pairs into orbits of minimally transitive permutation groups of degree \(n\). ([knowledge.lancashire.ac.uk](https://knowledge.lancashire.ac.uk/id/eprint/13044/1/Final.pdf))

Every vertex-transitive graph admits such a group. For each representative orbit partition, the neighborhood of one fixed vertex determines the entire graph: its adjacency relation is a union of pair-orbits, and every pair-orbit meets the row of that vertex. Thus there are at most
\[
\sum_{j=0}^{d_n}\binom{n-1}{j}=2^{o(n)}
\]
possible exceptional graphs per partition. Multiplication gives the asserted bound.

In fact the exceptional **proportion** among connected isomorphism classes is at most \(2^{-n/2+o(n)}\). Su and Xia’s Lemma 6.3 gives at least \(2^{n/2-o(n)}\) vertex-transitive classes in total, and at least half are connected because complementation injects the disconnected classes into the connected ones. This distinguishes exponential rarity from Thomassen’s conclusion: even one exception at each of infinitely many orders would still disprove the conjecture. ([arxiv.org](https://arxiv.org/html/2611.23641v1))