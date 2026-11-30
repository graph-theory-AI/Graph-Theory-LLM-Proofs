```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The general problem remains open, but every connected bipartite vertex-transitive graph with p^a vertices in each part, for p prime and a at least 1, has a Hamilton cycle.",
  "would_publish": true,
  "caveats": "The proof uses Lemma 2.4 of arXiv:2611.13415v1. It does not settle all graphs of order 2p^a or all bipartite vertex-transitive graphs.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Farzad Maghsoudi, Dragan Marušič, Bobby Miraftab, Hamilton cycles in vertex-transitive graphs of prime-power order, arXiv:2611.13415",
    "Jie Ma, Ziyuan Zhao, Linear circumference in vertex-transitive graphs, arXiv:2610.02053",
    "Bowen Li, Abhishek Methuku, A nearly linear bound for the Lovász conjecture, arXiv:2609.38135",
    "Matija Bucić, Micha Christoph, Alexey Pokrovskiy, Raphael Steiner, Towards the Lovász conjecture via sublinear expanders, arXiv:2606.09742",
    "Sergey Norin, Raphael Steiner, Stephan Thomassé, Paul Wollan, Small hitting sets for longest paths and cycles, arXiv:2505.08634",
    "Tianlei Zhou, On Hamilton cycles in connected vertex-transitive graphs of order 2pq, arXiv:2608.02349",
    "Hao Yu, Tianlei Zhou, On Hamilton cycles in quasiprimitive graphs of order 2pq, arXiv:2610.35976",
    "Misa Nakanishi, Proof of Lovász conjecture for odd order, arXiv:2407.00646"
  ],
  "new_relative_to": "Maghsoudi–Marušič–Miraftab prove Hamiltonicity for prime-power total order and for strongly connected cyclic layers with a p-group regular on each layer. The stabilizer reduction below removes the regularity requirement for a transitive graph with a cyclic quotient on at most p independent blocks of prime-power size. In particular it gives the bipartite order 2p^a case for unbounded a and odd p."
}
```

## Phase 1 — Status as of November 30, 2026

I found no proof or counterexample for the unrestricted finite Hamilton-path problem. I checked recent arXiv papers, papers citing the bounds in the review, and the `openai/math` manuscript index. The November prime-power paper explicitly distinguishes its theorem from the still-open general question. ([arxiv.org](https://arxiv.org/html/2611.13415v1))

- **General bound.** The review’s \(\Omega(n^{13/21})\) is no longer the best bound. Norin–Steiner–Thomassé–Wollan had already obtained \(\Omega(n^{9/14})\); Bucić–Christoph–Pokrovskiy–Steiner obtained \(n^{2/3-o(1)}\), and Li–Methuku obtained \(n^{1-o(1)}\). The strongest general result I found is **Ma–Zhao, Theorem 1.1**: the circumference is at least \(cn\) for an absolute \(c>0\), and at least \((1-d^{-1/100})n\) for sufficiently large degree \(d\). Their paper describes the role of GPT-6 in developing the proof. Neither bound gives a spanning path. ([arxiv.org](https://arxiv.org/abs/2505.08634v2))
- **Exact Hamiltonicity.** On November 10, Maghsoudi–Marušič–Miraftab posted a proof that **every connected vertex-transitive graph of prime-power order at least three has a Hamilton cycle** (Theorem 1.1). They disclose AI assistance on the cyclic-layer and connectivity arguments. There are also new results of Zhou and of Yu–Zhou for particular group actions at order \(2pq\); neither paper claims all orders \(2pq\). ([arxiv.org](https://arxiv.org/html/2611.13415v1))
- **Degree threshold.** The Bradač–Bucić–Christoph–Hunter–Janzer–Müyesser AI-assisted draft has a public Lean formalization for connected Cayley graphs of sufficiently large order and degree at least \(C(\log n)^{13}/\log\log n\). Bucić lists an extension to vertex-transitive graphs as work in preparation. The formalized statement is the Cayley one, not the unrestricted Lovász conjecture. ([github.com](https://github.com/shengtongz/lovasz-opus))

I do **not** use the odd-order claim from the review. The proof of Nakanishi’s Lemma 3.1 infers from vertex transitivity that an automorphism can cycle a prescribed ordered tuple. Already for three distinct vertices \(x,y,z\) with \(x\sim y\) and \(y\not\sim z\), no automorphism can send \(x\) to \(y\) and \(y\) to \(z\). This is a gap in the proof, not a counterexample to its conclusion. ([arxiv.org](https://arxiv.org/html/2407.00646v3))

## Phase 2 — A mixed-order Hamiltonicity theorem

**Theorem.** Let \(X\) be a finite connected simple graph. Suppose a vertex-transitive group of automorphisms preserves a partition into \(r\) independent sets of size \(p^a\), where \(p\) is prime and \(2\le r\le p\). Suppose the simple quotient on the sets is \(C_r\), with \(K_2\) in place of \(C_2\). If \(|V(X)|>2\), then \(X\) has a Hamilton cycle.

**In particular, every connected bipartite vertex-transitive graph of order \(2p^a\), \(a\ge1\), has a Hamilton cycle and hence a Hamilton path.** Indeed, its bipartition is unique up to interchange, and transitivity makes the two parts equal in size.

The point is the **unbounded exponent** with no degree hypothesis. The orders \(2p\) and \(2p^2\) were treated previously, and \(p=2\) is covered by the November prime-power theorem. For odd \(p\), the total order \(2p^a\) is not a prime power. Nor can one simply apply a regular-layer theorem: a Sylow subgroup transitive on a part need not act freely there. The proof below handles its point stabilizers. I did not find this mixed-order statement in the literature searched. ([arxiv.org](https://arxiv.org/abs/1808.08553))

### 1. A criterion for lifting a quotient cycle

The input from Maghsoudi–Marušič–Miraftab is their **Lemma 2.4**. Suppose a digraph has layers \(F_0,\ldots,F_{\ell-1}\), all arcs go from \(F_i\) to \(F_{i+1}\) modulo \(\ell\), and every such transition is nonempty. If a \(p\)-group \(R\) acts by automorphisms, regularly on each layer, then strong connectivity implies a directed Hamilton cycle. To see that this is their formulation, choose \(v_i\in F_i\) and identify \(g v_i\) with \((g,i)\). The allowed arcs are then precisely \((g,i)\to(gs,i+1)\) for \(s\) in a fixed nonempty subset \(S_i\subseteq R\). ([arxiv.org](https://arxiv.org/html/2611.13415v1))

In this setting **weak connectivity suffices**. The \(R\)-translates of any one arc form a perfect matching from its layer to the next. Given a particular arc, take its matching and choose one matching at every other transition. Their union is a permutation of the vertex set, so the chosen arc lies on a directed cycle. Thus every weak component is strongly connected. Also every component meets every layer, since from every vertex one can advance to the next layer.

**Lifting criterion.** Let \(J\le\operatorname{Aut}(X)\) be a \(p\)-group generated by its point stabilizers \(J_x\). Suppose some \(N\le J\) acts regularly on each \(J\)-orbit. If the \(J\)-orbits have a spanning cyclic ordering \(F_0,\ldots,F_{\ell-1}\), \(\ell\ge2\), with an edge between each consecutive pair, then \(X\) has a Hamilton cycle provided \(|V(X)|>2\).

**Proof.** Retain the arcs of \(X\) from \(F_i\) to \(F_{i+1}\), taking both directions when \(\ell=2\), and call the resulting digraph \(Y\). Every weak component meets \(F_0\). The group \(J\) preserves \(Y\) and is transitive on \(F_0\), so it is transitive on the weak components.

Suppose there is more than one component. Its setwise stabilizer in \(J\) is then proper and lies in a maximal proper subgroup \(M<J\). Since \(J\) is a finite \(p\)-group, \(M\) is normal. Consequently **all** component stabilizers, being conjugate, lie in \(M\). But \(J_x\) stabilizes the component containing \(x\), so
\[
J=\langle J_x:x\in V(X)\rangle\le M,
\]
a contradiction. Hence \(Y\) is weakly connected. The regular-layer lemma applied with \(R=N\) gives the required cycle. \(\square\)

### 2. Finding a group regular on all the smaller orbits

**Stabilizer lemma.** Let \(T\) be a finite transitive permutation group on \(\Omega\), and let \(P\triangleleft T\) be a \(p\)-group with at most \(p\) orbits. If \(P\) does not act freely, there exist groups
\[
1<N\le J\le P,\qquad J\triangleleft T,
\]
such that \(J\) is generated by its point stabilizers and \(N\) acts regularly on every \(J\)-orbit.

**Proof.** Use the characteristic series \(1=Z_0<Z_1<\cdots<Z_s=P\) obtained by taking \(Z_{i+1}/Z_i\) to be the elements of order dividing \(p\) in the center of \(P/Z_i\). Each factor is central and elementary abelian; the series reaches \(P\) since a nontrivial finite \(p\)-group has a central element of order \(p\).

Take the first \(i\) such that \(H_x=P_x\cap Z_i\ne1\) for some \(x\). By transitivity of \(T\) and characteristicity of the series in \(P\), this holds for every \(x\). The projection
\[
\pi:Z_i\longrightarrow Z_i/Z_{i-1}
\]
is injective on every \(H_x\). Put \(J=\langle H_x:x\in\Omega\rangle\). Then \(J\triangleleft T\), and \(J_x=H_x\) because \(J\le Z_i\).

Write \(W=\pi(J)\). The subspaces \(U_x=\pi(H_x)\le W\) have equal dimension. Moreover, \(U_x\) is constant on each \(P\)-orbit: conjugation by \(P\) is trivial on the central factor \(Z_i/Z_{i-1}\). There are therefore at most \(p\) distinct \(U_x\).

These subspaces have a **common complement** \(L\) in \(W\). Indeed, start with \(L=0\). While \(\dim L<\dim W-\dim U_x\) and \(L\) meets every \(U_x\) trivially, each \(L+U_x\) is proper. At most \(p\) proper subspaces cannot cover an \(\mathbb F_p\)-space: each has at most \(|W|/p\) elements and they share zero. Adjoin to \(L\) a vector outside their union. This preserves trivial intersection with every \(U_x\) and proves the assertion by iteration.

Now take \(N=(\pi|_J)^{-1}(L)\). For every \(x\), the direct sum \(W=L\oplus U_x\) and injectivity on \(J_x\) give
\[
N\cap J_x=1,\qquad NJ_x=J.
\]
Thus \(N\) acts freely and \(Nx=Jx\). Finally \(N\ne1\): otherwise all \(J\)-orbits would be singletons, whereas the nontrivial permutation group \(J\) acts faithfully on \(\Omega\). \(\square\)

The distinction between \(J\) and \(N\) matters. The complement \(L\) need not be invariant under the group permuting the original blocks. It is **\(J\)** that supplies the invariant quotient, and **\(N\)** that supplies regularity for the lift.

### 3. Proof of the theorem

Let \(A\) be the given transitive automorphism group, let \(\mathcal B\) be the partition, and put \(K=\ker(A\curvearrowright\mathcal B)\). Choose \(P\in\operatorname{Syl}_p(K)\).

First, \(P\) is transitive on each \(B\in\mathcal B\). The setwise stabilizer \(A_B\) acts transitively on \(B\). For \(r=2\), \(A_B=K\); for \(r\ge3\), \([A_B:K]\le2\), since a vertex stabilizer of the quotient cycle has order two. In the latter case \(p\ge3\). Hence \(P\) is Sylow in \(A_B\) in either case. For \(x\in B\), orbit–stabilizer gives
\[
|Px|\ \ge\ \frac{|A_B|_p}{|A_x|_p}=p^a=|B|,
\]
where \(|H|_p\) is the \(p\)-part of \(|H|\).

Also \(T=N_A(P)\) is vertex-transitive. Indeed, Sylow conjugacy in \(K\triangleleft A\) gives \(A=KT\), so \(T\) has the same action on the blocks as \(A\); inside each block, \(P\le T\) is transitive. We now have \(P\triangleleft T\) with exactly \(r\le p\) orbits.

Induct on \(a\). At \(a=0\) the graph is its prescribed quotient; for lifting purposes only, use the two opposite arcs when that quotient is \(K_2\).

If \(P\) acts freely, it acts regularly on every block. Orient all edges forward around the quotient cycle, or in both directions for \(r=2\). No undirected edge is lost, so the resulting digraph is weakly connected. The regular-layer lemma gives a Hamilton cycle.

Otherwise apply the stabilizer lemma, obtaining \(J,N\). Form the simple quotient \(Q=X/J\) on the \(J\)-orbits. It is connected and vertex-transitive because \(J\triangleleft T\). Each original block becomes an independent set of \(p^a/|N|\) vertices in \(Q\), and the quotient on these \(r\) sets is unchanged. Since \(|N|>1\), induction gives a spanning cyclic ordering of \(Q\), using the two-vertex convention if necessary. The lifting criterion now gives a Hamilton cycle of \(X\). This completes the induction. Deleting one cycle edge gives the Hamilton path. \(\square\)

**Limit of the argument.** Bipartiteness makes the two-layer case work because every edge crosses between the layers. With two orbits but also edges *inside* the orbits, the crossing edges alone can be disconnected. The regular-layer step then need not apply. Thus the result excludes an unbounded mixed-order class of counterexamples without assuming that an arbitrary vertex-transitive graph has this structure.