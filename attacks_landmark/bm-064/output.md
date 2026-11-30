```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I obtain the full k-vertex intersection when n ≤ 11k − 40, and without an order bound when deleting one of the two cycles leaves a forest or a graph with no five-vertex path.",
  "would_publish": true,
  "caveats": "The unrestricted conjecture remains open; the constant 40 uses the noncomplete-component refinement stated immediately after Jung's Theorem 1.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Jie Ma, Bo Ning, Ziyuan Zhao, Longest cycles intersect linearly in highly connected graphs, arXiv:2609.20724",
    "Juan Gutiérrez, An improved bound for the intersection of two longest cycles in k-connected graphs, arXiv:2611.07145",
    "Juan Gutiérrez, Christian Valqui, On two conjectures about the intersection of longest paths and cycles, arXiv:2310.03849, DOI:10.1016/j.disc.2024.114148"
  ],
  "new_relative_to": "Gutiérrez's Theorem 1 gives the exact conclusion for n ≤ 9k − 30, and his Lemma 9 requires that both cycle exteriors exclude a four-vertex path. The argument below gives n ≤ 11k − 40 and a one-sided exclusion of a five-vertex path."
}
```

## Phase 1 — Status as of November 30, 2026

I found **two advances since September 10, but no proof or disproof of the unrestricted conjecture**.

- On **September 17, 2026**, Ma, Ning and Zhao proved that any two longest cycles in a \(k\)-connected graph share at least \(k/600\) vertices, the first general linear bound (arXiv:2609.20724, Theorem 1.2). Their §9 also mentions a constant close to \(1/20\); \(1/600\) is the constant in the stated theorem. This supersedes the \(\Omega(k^{8/11})\) bound in the review. ([arxiv.org](https://arxiv.org/abs/2609.20724v1))
- On **November 4, 2026**, Gutiérrez proved the lower bound \(\min\{k,10k-n-30\}\), establishing the exact conclusion for \(n\le 9k-30\) (arXiv:2611.07145, Theorem 1). His Lemma 9 establishes it, independently of \(n\), if neither cycle exterior contains a four-vertex path. ([arxiv.org](https://arxiv.org/html/2611.07145v1))

I searched by conjecture name, by the titles and arXiv identifiers of the recent papers, and for later citing or AI-assisted work. I also checked the `openai/math` results overview. One correction to the supplied review: Theorem 16 of Gutiérrez–Valqui has \(\min\{\mathbf{k},8k-n-16\}\), not \(\min\{\mathbf{n},8k-n-16\}\); the discrepancy is also present in their arXiv abstract. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

## Phase 2 — A stronger order bound and two one-sided cases

**Theorem.** Let \(C,D\) be longest cycles in a finite \(k\)-connected graph \(G\), \(k\ge2\). Write \(n=|V(G)|\), \(\delta=\delta(G)\), and \(m=|V(C)\cap V(D)|\). Then
\[
\boxed{m\ge \min\{k,\,12\delta-n-40\}.}
\]
In particular, Smith’s conclusion holds for \(n\le 11k-40\).

Independently of \(n\), **either** of the following conditions suffices for \(m\ge k\):

1. \(G-V(C)\) is a forest.
2. \(G-V(C)\) contains no \(P_5\), where \(P_5\) means a five-vertex path, **not necessarily induced**.

There is no restriction on \(G-V(D)\) in either statement.

### 1. Counting attachments to an exterior component

Put \(c=|C|=|D|\), and write \(G-C=G-V(C)\). We may assume \(C\) is not Hamiltonian. Let \(r\) be the maximum number of vertices in a path in \(G-C\). We know \(m\ge2\) by the classical two-connected case. Between consecutive common vertices on \(D\) there are at most \(r\) internal vertices, so
\[
c\le (r+1)m. \tag{1}
\]
Thus, to prove \(m\ge k\), it suffices to get \(c>(r+1)(k-1)\). ([arxiv.org](https://arxiv.org/html/2611.07145v1))

Choose a component \(H\) of \(G-C\) containing an \(r\)-vertex path. We will sometimes partition \(H\) into connected sets \(H_v\), indexed by the vertices of a graph \(J\). Each \(H_v\) has a designated vertex \(h_v\), and the edges between different sets are exactly the edges \(h_vh_w\) for \(vw\in E(J)\). Singleton sets are allowed.

List the vertices of \(N_C(H)\) cyclically as \(x_1,\ldots,x_z\). Label position \(i\) by the nonempty set
\[
S_i=\{v:x_i\text{ has a neighbor in }H_v\}.
\]
We have \(z\ge k\): otherwise \(N_C(H)\) separates \(H\) from a remaining vertex of \(C\). Here \(c\ge k+1\), as is seen by taking an endpoint and its farthest neighbor on a longest path in \(G\). Put \(t=z-k\).

We need two inequalities. First, for every proper \(B\subsetneq V(J)\),
\[
\#\{i:S_i\subseteq B\}
 \le t+|N_J(V(J)\setminus B)|
 \le t+|B|, \tag{2}
\]
where \(N_J\) denotes external neighborhood. Indeed, put \(I=V(J)\setminus B\). Delete the \(x_i\) whose labels meet \(I\), together with the representatives \(h_v\) for \(v\in N_J(I)\). This separates the sets indexed by \(I\) from the remainder of \(C\); if all of \(C\) was deleted, the deletion already has size at least \(k\). This proves (2).

Second, let \(p_J(v,w)\) be the maximum length in **edges** of a simple \(v,w\)-path in \(J\), with \(p_J(v,v)=0\). For the length \(\ell_i\) of the forward arc \(x_iCx_{i+1}\), cyclically indexed, we have
\[
\ell_i\ge 2+\max_{v\in S_i,\;w\in S_{i+1}}p_J(v,w). \tag{3}
\]
For distinct \(v,w\), route through the representatives along a longest \(v,w\)-path, using the connected end sets to reach the two attachment edges. For \(v=w\), connectedness of \(H_v\) gives a route of length at least two. Replacing the arc of \(C\) by the exterior route proves (3).

### 2. The forest case: retain the cyclic order of the labels

Suppose \(H\) is a tree. Delete the edges of an \(r\)-vertex path in \(H\); the resulting components give exactly the partition above with \(J=1\,2\cdots r\). I claim that
\[
c\ge (r+1)k-(r-1). \tag{4}
\]
For \(r=1\), this follows from \(\ell_i\ge2\) and \(z\ge k\). Assume \(r\ge2\).

For each label let
\[
a_i=\min S_i-1,\qquad b_i=r-\max S_i,\qquad
e_i=a_i+b_i,\qquad d_i=a_i-b_i.
\]
The farthest distance between two consecutive labels on the path \(J\) is
\[
r-1-\min\{a_i+b_{i+1},\,b_i+a_{i+1}\}.
\]
Consequently (3), summed around \(C\), gives
\[
c\ge (r+1)z-\sum_i e_i+\tfrac12\sum_i|d_i-d_{i+1}|
  \ge (r+1)z-\sum_i e_i+W, \tag{5}
\]
where \(W=\max_i d_i-\min_i d_i\). The variation term is useful: labels concentrated near opposite ends of the path cannot all produce short arcs.

Applying (2) with \(B=V(J)\setminus\{v\}\) shows that at most \(t+\deg_J(v)\) labels omit \(v\). Hence
\[
\sum_i e_i\le\sum_i(r-|S_i|)\le rt+2(r-1).
\]
If \(W\ge r-1\), it follows that \(\sum_i e_i-W\le rt+r-1\).

If \(W<r-1\), at most \(t+1\) labels have \(a_i>0\), and at most \(t+1\) have \(b_i>0\), by the same bound at the two endpoints. Let \(s\) be the number having both positive. These contribute at most \(s(r-1)\) to \(\sum e_i\). On labels with only \(a_i>0\), we have \(e_i=d_i\); on those with only \(b_i>0\), we have \(e_i=-d_i\). Also \(\min d_i\le0\le\max d_i\), since each endpoint occurs in a label. Thus
\[
\sum_i e_i\le s(r-1)+(t+1-s)W\le(t+1)(r-1).
\]
In either case (5) gives \(c\ge(r+1)k+t-(r-1)\), proving (4).

Since the right side of (4) exceeds \((r+1)(k-1)\), (1) proves \(m\ge k\). In fact, **only the component attaining \(r\) had to be a tree**.

### 3. The one-sided \(P_5\)-free case

Here is a counting observation for the cyclic sequence of labels. Write \(h=|V(J)|\ge2\), and let \(b_v^\ast\) be the number of consecutive pairs both labeled exactly \(\{v\}\). Then
\[
\sum_{v\in B}b_v^\ast\le t\quad(B\subsetneq V(J)),\qquad
(h-1)\sum_v b_v^\ast\le ht. \tag{6}
\]
Indeed, if the singleton \(\{v\}\) occurs \(s_v>0\) times, it contributes at most \(s_v-1\) such pairs: by (2), \(s_v\le t+1<z\). Apply (2) to the subset of \(B\) consisting of the occurring singleton types and subtract its cardinality. This gives the first inequality; summing it over the \(h\) complements of single vertices gives the second.

In particular, if \(J\) is Hamiltonian-connected, every gap has length at least \(h+1\) except possibly a pair of identical singleton labels. Such a pair loses at most \(h-1\) from that bound. Thus
\[
c\ge(h+1)z-(h-1)\sum_v b_v^\ast\ge(h+1)k+t. \tag{7}
\]
This handles cliques of every order, a fact we will also use in the density bound.

Now assume \(G-C\) contains no \(P_5\), so \(r\le4\). Trees have already been handled. If \(r\le3\), the only possible cyclic component attaining \(r\) is a triangle, handled by (7). For \(r=4\), the remaining possibilities for \(H\) are:

- \(C_4\), \(K_4-e\), or \(K_4\);
- a triangle with one or more leaves all attached to the same triangle vertex.

Indeed, a four-cycle with any additional vertex in its component gives a \(P_5\). If there is a triangle but no four-cycle, an outside vertex cannot have two neighbors on the triangle, and a two-edge path entering the triangle from outside gives a \(P_5\). Finally, leaves at distinct triangle vertices also give a \(P_5\).

We show \(c\ge5k-4\) in all four cases. Use singleton sets for the four-vertex graphs. In the triangle-with-leaves case, retain one leaf and put all other leaves in the set of their common neighbor. In each case \(J\) now has four vertices. For a set \(U\) of positions write \(e(U)\) for the number of cyclic gaps internal to \(U\); for disjoint sets \(U,V\), write \(e(U,V)\) for the number between them. By (3), it suffices to bound the total loss
\[
T=\sum_i\left(3-\max_{v\in S_i,\;w\in S_{i+1}}p_J(v,w)\right)
\]
by \(5t+4\), since \(c\ge5z-T\).

**Square.** Let \(U_1,U_2\) consist of labels wholly within the respective bipartition classes. Each has size at most \(t+2\) by (2). Opposite-class endpoints admit a three-edge path; distinct same-class endpoints admit a two-edge path. Thus, by (6),
\[
T\le e(U_1)+e(U_2)+2\sum_v b_v^\ast
 \le 2(t+2)+8t/3\le5t+4.
\]

**Diamond.** Every pair of distinct vertices except the two degree-three vertices admits a spanning path. Those two admit a two-edge path. If \(U\) consists of labels contained in that exceptional pair, then
\[
T\le e(U)+3\sum_v b_v^\ast\le(t+2)+4t.
\]
The case \(K_4\) follows directly from (7).

**Triangle with a leaf.** Name the triangle \(b,u,v\), with leaf \(a\) at \(b\). Define
\[
U=\{i:S_i\cap\{u,v\}=\varnothing\},\qquad V=\{i:a\notin S_i\}.
\]
By the **first** inequality in (2), \(|U|,|V|\le t+1\): the external neighborhoods in \(J\) of \(\{u,v\}\) and of \(\{a\}\) are both \(\{b\}\). Put \(N=U\cap V\), the positions labeled \(\{b\}\), and \(O=\overline{U\cup V}\). Then
\[
T\le 2e(U)+e(V)+e(N,O)+b_a^\ast+2b_u^\ast+2b_v^\ast. \tag{8}
\]
To check this, a gap admitting \(a\) at one end and \(u\) or \(v\) at the other has zero loss. Inside \(U\), distinct available endpoints \(a,b\) cost two; inside \(V\), distinct triangle endpoints cost one. Identical singleton labels account for the correction terms, with a pair of \(\{b\}\)'s already counted three times. The only other gap not admitting spanning endpoints is an \(N,O\) gap, of loss one.

Now \(2e(U)+e(N,O)\le2|U|\), by counting incidences at \(U\). Also \(b_a^\ast+b_u^\ast+b_v^\ast\le t\) by (6). Hence (8) is at most \(3(t+1)+2t=5t+3\).

This finishes the cases. For \(r=4\) we have \(c\ge5k-4>5(k-1)\), so (1) proves \(m\ge k\). The one-sided \(P_5\)-free assertion follows.

### 4. Deduction of the order bound

Suppose \(m<k\). For \(k\le5\) this is already impossible by the known small-connectivity results; in fact the exact conjecture is known through \(k=8\). So we may use 6-connectivity. ([emis.de](https://emis.de/ft/51999))

By the preceding proof, \(r\ge5\). The chosen component \(H\) is **not complete**: otherwise \(h=|H|=r\), and (7) and (1) would imply \(m\ge k\). Nor is \(H\) a quasistar in Jung’s terminology, since every quasistar has longest path order at most four.

We can therefore apply H. A. Jung, *Long Cycles in Graphs with Moderate Connectivity*, Theorem 1(i), with connectivity parameter **six**, including the noncomplete-component refinement stated immediately after the theorem on p. 765. The base bound is \(6d(v)-24\) for some \(v\in H\), and the refinement adds four. Thus
\[
c\ge 6\delta-20.
\]
The distinction between a complete and a noncomplete component is what saves eight vertices in the resulting order threshold. ([page-one.springer.com](https://page-one.springer.com/pdf/preview/10.1007/978-3-642-46908-4_86))

Finally,
\[
m=2c-|V(C)\cup V(D)|\ge2c-n\ge12\delta-40-n.
\]
This proves the claimed minimum. Since \(\delta\ge k\), it establishes Smith’s conclusion for \(n\le11k-40\).

### What can be guaranteed for larger orders?

There is also a near-\(k\) bound well beyond the linear-order regime. For any integer \(2\le q\le k\) with \(6q\le\delta\),
\[
m\ge\min\{\delta-q+3,\;2q(\delta-q+2)-n\}. \tag{9}
\]
Indeed, if \(r\ge q-1\), apply Ma–Ning–Zhao’s circumference theorem (arXiv:2606.03696, Theorem 1.2) with parameter \(q\), then use \(m\ge2c-n\). If \(r\le q-2\), apply the same theorem with parameter \(r+1\). It gives \(c\ge(r+1)(\delta-r+1)\), so (1) gives \(m\ge\delta-r+1\ge\delta-q+3\). The Hamiltonian case is immediate. ([arxiv.org](https://arxiv.org/html/2606.03696v1))

For example, take \(q=\lceil n/k\rceil+2\). Whenever \(q\le k/6\), the second term of (9) is at least \(qk-n\ge2k\), giving
\[
m\ge k+1-\lceil n/k\rceil.
\]
Thus for \(k\to\infty\) and \(n=o(k^2)\), the intersection is at least \((1-o(1))k\). This does not eliminate a small positive deficit. In particular, the argument does not rule out a violating pair at larger orders when both exteriors have a non-tree, noncomplete component attaining longest path order at least five.