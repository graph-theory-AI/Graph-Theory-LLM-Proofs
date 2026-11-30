```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The general problem remains open, but the generalized degree polynomial already distinguishes every tree with exactly one or two vertices whose degrees are not 1 modulo a fixed odd integer.",
  "would_publish": true,
  "caveats": "The theorem requires at least one exceptional vertex. The subdivision result below also has explicit parity or end-order hypotheses. Neither result settles Stanley's conjecture, and the priority search is not exhaustive.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Keyang Feng, Reconstructing trees of diameter six from the ordinary chromatic symmetric function, Kyf-eng/diameter-six-chromatic-trees, v1.1.0, commit 2f6dc0b, November 27, 2026",
    "Rosa Orellana and Mario Tomba, Proper implies improper for the chromatic symmetric function, arXiv:2611.18940",
    "Saad A. Awan, First-Derivative Chromatic Symmetric Reconstruction for Proper Trees, arXiv:2609.13464v2",
    "Zijian Zeng, Multiplicity-Isolated Cores and Chromatic Symmetric Reconstruction of Trees, arXiv:2608.18179",
    "Cinna Davis / WadeDavis Codex research session, Recovering unequal core shapes across a balanced tree edge, November 2026, online research note",
    "José Aliste-Prieto, Jeremy L. Martin, Jennifer D. Wagner and José Zamora, Chromatic symmetric functions and polynomial invariants of trees, arXiv:2402.10333, DOI 10.1112/blms.13144",
    "Ricky Ini Liu and Michael Tang, Generalized degree polynomials of trees, arXiv:2411.18972",
    "Sam Heil and Caleb Ji, On an Algorithm for Comparing the Chromatic Symmetric Functions of Trees, arXiv:1801.07363"
  ],
  "new_relative_to": "Aliste-Prieto–Martin–Wagner–Zamora recover the generalized degree polynomial, and prior polarized versions keep track of two supplied vertices. Here degree residues recover enough of the polarized data from the ordinary, unmarked polynomial to reconstruct the tree. A second application removes the large-subdivision threshold in the Davis/Codex single-edge result for odd-degree trees when the number of inserted vertices is odd or the two end orders differ."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no general proof and no counterexample. The most consequential update to the supplied review is that diameter six is now covered, including nonproper trees.** Keyang Feng’s November 27 manuscript, *Reconstructing trees of diameter six from the ordinary chromatic symmetric function*, Theorem 1.1, assumes diameter six only for the first tree; the comparison tree is arbitrary. Corollary 1.2 gives diameter at most six. I checked the tagged manuscript and the final Lean declaration `diameterSix_against_arbitrary`, but did not independently rebuild it. Feng explicitly credits OpenAI Codex with developing the arguments and formalization. ([raw.githubusercontent.com](https://raw.githubusercontent.com/Kyf-eng/diameter-six-chromatic-trees/v1.1.0/paper/paper.tex))

There are also advances in unbounded diameter. Zeng’s Theorem 1.1 reconstructs proper trees when every nonleaf of the weighted core has a weight occurring nowhere else. Awan’s Theorem 1 distinguishes that class among proper trees using only a first derivative. Orellana and Tomba’s Corollary 4.12 reduces the full conjecture, for **each** fixed \(k\ge2\), to proper trees whose leaf components all have order \(k\); it does not prove that subclass distinguishable. The Davis/Codex notes give, among other results, reconstruction after sufficiently many subdivisions of any one edge, and reconstruction at certain leaf-rich centroids. ([arxiv.org](https://arxiv.org/abs/2608.18179))

I searched recent arXiv work, follow-up work on the generalized degree polynomial, the OpenAI math index, and independent AI-assisted manuscripts, including searches specifically for degree parity and single-edge subdivisions. The all-trees computational bound I could substantiate is still **29 vertices**, due to Heil and Ji. Nishimura’s similarly titled theorem is for the second Kneser chromatic function, not the ordinary CSF. Also, 2009 is not the date of origin of Stanley’s question: it was raised in 1995 and posed again in 1999. ([arxiv.org](https://arxiv.org/abs/1801.07363))

## Phase 2 — Reconstruction from exceptional degrees

**Theorem 1.** Fix \(m\ge2\). Call a vertex exceptional if its degree is not \(1\bmod m\). A tree \(T\) is determined among all finite trees by its **generalized degree polynomial**, hence by \(X_T\), in each of the following cases:

1. There is exactly one exceptional vertex.
2. There are exactly two exceptional vertices, and \(m\) is odd.
3. There are exactly two exceptional vertices, and they are adjacent.

For example, start with **any** tree having only degrees \(1\) and \(4\), and insert two degree-two vertices, on the same edge or on different edges. Take \(m=3\). The resulting tree is reconstructible, with no restriction on the distance between the insertions, the diameter, or the number of branching vertices. Taking \(m=2\) in the first case also covers every tree with a unique even-degree vertex, including every nontrivial full binary tree with its root forgotten. Its two principal branches need not be identical, unlike the repeated-branch hypothesis in the earlier AI-assisted result. ([itsdavis.com](https://itsdavis.com/solved-conjectures/docs/research-results/stanley-tree-subdivisions/two-branches/))

### What the ordinary polynomial tells us

For \(S\subseteq V(T)\), let \(b(S)\) be the number of edges leaving \(S\), and let \(c(S)\) be the number of components of \(T[S]\), with \(c(\varnothing)=0\). Use the polynomial
\[
Z_T(x,y,u)=\sum_{S\subseteq V(T)}x^{|S|}y^{b(S)}u^{c(S)}.
\]
This is just the generalized degree polynomial in different coordinates: the number of internal edges is \(|S|-c(S)\). Aliste-Prieto–Martin–Wagner–Zamora, Theorem 6, show that \(X_T\) determines it. Singleton terms give the degree multiset, so a competing tree with the same polynomial has the same exceptional degrees. ([arxiv.org](https://arxiv.org/abs/2402.10333))

The key identity is
\[
\boxed{\ \sum_{v\in S}(\deg_T(v)-1)=|S|+b(S)-2c(S).\ } \tag{1}
\]
Thus every monomial of the *unmarked* polynomial tells us the sum of the exceptional residues in the contributing sets.

We will use a rooted reconstruction fact. For a rooted tree \(A\), put
\[
K_A(x,y)=\sum_{\substack{S\ni\mathrm{root}\\ A[S]\ {\rm connected}}}
x^{|S|}y^{b_A(S)}.
\]
If \(B\) runs through the branches at the root, rooted at their attachment vertices, then
\[
K_A=x\prod_B(y+K_B). \tag{2}
\]
Indeed, omitting a branch creates one boundary edge; entering it requires a connected set containing its root. Each \(y+K_B\) is monic in \(x\), reduces modulo \(y\) to \(x^{|B|}\), and has constant coefficient \(y\) in \(x\). It is therefore Eisenstein at \(y\). Unique factorization in \(\mathbb Q[y,x]\), followed by induction, recovers \(A\) as a rooted tree. This is the classical rooted-subtree reconstruction mechanism; the task here is to recover its input without being given a root. ([davideisenstat.com](https://www.davideisenstat.com/cv/EisenstatGR08.pdf))

With **one** exceptional vertex \(p\), (1) has nonzero residue precisely when \(p\in S\). Keep those monomials and take the coefficient of \(u\). The result is \(K_{T,p}\), proving case 1.

### Two exceptional vertices of different residues

Let \(p,q\) have distinct nonzero residues \(a,b\) for \(\deg-1\). Residue \(a\) means that \(S\) contains \(p\) and avoids \(q\); residue \(b\) means the reverse. This remains true when \(a+b=0\). In particular, we know the two connected-set polynomials for these two events separately.

Here is how to use the first one. Write the path as \(v_0=p,\ldots,v_\ell=q\). For \(i<\ell\), let \(F_i\) count connected sets containing \(v_i\) and avoiding \(q\) on the forward side of \(v_i\), with boundary measured on that side. For \(i=0\) the side is the whole tree, so \(F_0\) is known. Put \(F_\ell=0\). Then
\[
F_i=x\,(y+F_{i+1})\prod_{B\text{ off the path at }v_i}(y+K_B). \tag{3}
\]
Every nonzero \(F_i\) is divisible by \(xy\): the selected set contains \(v_i\) but omits \(q\) in the same ambient tree. Consequently
\[
\frac{F_i}{xy}
=\left(1+\frac{F_{i+1}}y\right)\prod_B(y+K_B).
\]
The first factor takes value \(1\) at \((x,y)=(0,0)\). The irreducible factors vanishing there are therefore **exactly** the off-path branch factors, with multiplicity. Normalize them to be monic in \(x\), recover the branches by (2), and divide them out. The quotient gives \(F_{i+1}\). Iteration stops at zero and reconstructs the path and every branch except those attached at \(q\). The first step of the reverse calculation, using the second known polynomial, recovers those as well.

### Two exceptional vertices of the same residue

Suppose now that the common residue is \(a\) and \(2a\ne0\bmod m\). The residues \(0,a,2a\) distinguish sets containing neither, exactly one, or both of \(p,q\). Write \(Z_{ij}\) for the contribution to \(Z_T\) when the two membership indicators are \(i,j\). We know
\[
Z_{00},\qquad Z_{01}+Z_{10},\qquad Z_{11}.
\]
The missing information is how to split the middle sum. The four-entry polynomial for *supplied*, ordered vertices is the polarized generalized degree polynomial studied by Liu and Tang. Here the determinant of that matrix can be recovered **without** knowing the split. ([users.math.msu.edu](https://users.math.msu.edu/group/combinatorics-graph-theory-seminar/tang.pdf))

First, let \(h\) be the number of vertices on the \(p\)-to-\(q\) path. A connected set containing both vertices contains this whole path, so
\[
[u]Z_{11}=x^h\prod_{B\text{ off the path}}(y+K_B). \tag{4}
\]
The least \(x\)-degree gives \(h\). By (2), the quotient gives the multiset of all rooted off-path branches. Importantly, it does **not** yet say where they attach.

To compute the determinant, give a selected vertex weight \(xu\), an unselected vertex weight \(1\), and each edge the matrix of weights
\[
M=\begin{pmatrix}1&y\\y&u^{-1}\end{pmatrix}.
\]
These weights give exactly \(Z_T\), since each internal selected edge cancels one power of \(u\). For a recovered branch \(B\), let \(L_{B,i}\) be its total contribution, including its attachment edge, conditional on the path vertex being in state \(i\). Both values are calculable from \(B\).

At path vertex \(v\), after summing over its attached branches, the diagonal matrix of vertex weights is
\[
D_v=\operatorname{diag}\left(\prod_{B\text{ at }v}L_{B,0},
                 \;xu\prod_{B\text{ at }v}L_{B,1}\right).
\]
The endpoint matrix \((Z_{ij})\) is the alternating product \(D_1 M D_2 M\cdots M D_h\). Hence
\[
\det(Z_{ij})=(u^{-1}-y^2)^{h-1}(xu)^h
                    \prod_B L_{B,0}L_{B,1}. \tag{5}
\]
**The right side does not depend on the attachment positions.** Everything in it was obtained from (4). We now know
\[
Z_{01}Z_{10}=Z_{00}Z_{11}-\det(Z_{ij}).
\]
Sum and product give the unordered pair \(\{Z_{01},Z_{10}\}\), including the repeated-root case. Add either member to \(Z_{11}\) and take \([u]\). This gives \(K_T\) rooted at one of \(p,q\), either of which suffices. Together with the different-residue argument, this proves case 2: in an odd-order cyclic group a nonzero \(a\) never satisfies \(2a=0\).

### The adjacent case when \(2a=0\)

Only the case of two identical order-two residues remains for case 3. Now we know only
\[
E=Z_{00}+Z_{11},\qquad O=Z_{01}+Z_{10}.
\]
Adjacency itself is recognizable: the number of connected two-vertex sets in \(O\) is
\(\deg(p)+\deg(q)-2\mathbf1_{\{pq\in E(T)\}}\).
Thus a competitor also has adjacent exceptional vertices.

Cut their edge, obtaining rooted halves \(A,B\). For a half \(A\), let \(D_A,I_A\) be the contributions to its own \(Z_A\) with its root absent and present, respectively. Substitute \(u=z^2\) and define
\[
P_A=D_A(x,y,z^2)+z^{-1}I_A(x,y,z^2).
\]
This is a polynomial. The two endpoint states across the cut edge give the factorization
\[
E(x,y,z^2)+\frac{O(x,y,z^2)}{yz}=P_A P_B. \tag{6}
\]
Indeed, selecting both roots merges two components, contributing \(z^{-2}I_AI_B\); selecting just one creates the boundary edge counted by \(y\).

Each \(P_A\) is irreducible in \(\mathbb Q(z)[y,x]\). Its constant coefficient in \(x\) is \(1\), its leading coefficient in \(x\) is \(z\), and at \(y=0\) it becomes \(1+z x^{|A|}\): only the empty and full sets have zero boundary. This specialization is irreducible over \(\mathbb Q(z)\), since its reciprocal \(x^{|A|}+z\) is Eisenstein at \(z\). The unit leading coefficient ensures that specialization preserves the \(x\)-degrees of any factors, and the constant coefficient rules out a nonunit factor independent of \(x\).

Equation (6) therefore determines the two factors, normalized to have constant coefficient \(1\) in \(x\). Finally, \([z]P_A=K_A\), and likewise for \(B\). Recover the rooted halves and join their roots. This proves Theorem 1.

## A further case: subdividing one edge of an odd-degree tree

**Theorem 2.** Let every vertex of \(T_0\) have odd degree. Delete an edge, leaving rooted ends \(A,B\) of orders \(a,b\), and replace the edge by a path with \(k\ge1\) new internal vertices. The resulting tree is distinguished among all trees if **\(k\) is odd or \(a\ne b\)**. In particular there is no lower bound on the subdivision length in terms of the sizes of the ends. This contrasts with the sufficient large-length bound for arbitrary ends in the Davis/Codex result. ([itsdavis.com](https://itsdavis.com/solved-conjectures/docs/research-results/stanley-tree-subdivisions/balanced-arms/))

The new vertices are precisely the degree-two vertices. Their number and the fact that they form one path transfer to every competitor: Liu–Tang’s Theorem 3.4(i) recovers the number of edges with two degree-two endpoints, which here is \(k-1\). An induced forest on \(k\) such vertices with \(k-1\) edges is a path. ([arxiv.org](https://arxiv.org/pdf/2411.18972))

Put \(Y_A=y+K_A,\ Y_B=y+K_B\). By (1), the connected-set polynomial separates sets meeting an **odd** number of the new vertices; call their polynomial \(W\). A connected set intersects the new path in an interval. For an odd interval length \(j<k\), its total contribution is
\[
x^j\bigl((k-j-1)y^2+y(Y_A+Y_B)\bigr).
\]
There are \(k-j-1\) intervals touching neither end and one touching each end. The full interval contributes \(x^kY_AY_B\).

Let \(J=\{j:1\le j<k,\ j\ \text{odd}\}\), \(H=y\sum_{j\in J}x^j\), and \(D=y^2\sum_{j\in J}(k-j-1)x^j\). If \(k\) is odd, completing the product gives
\[
x^k(W-D)+H^2=(x^kY_A+H)(x^kY_B+H).
\]
Divide each factor on the right by \(x\), hence the known left side by \(x^2\). Each resulting factor is monic in \(x\), reduces modulo \(y\) to a power of \(x\), and has constant coefficient \(y\). This includes \(k=1\), when the factors are simply \(Y_A,Y_B\). Eisenstein and (2) recover both rooted ends.

If \(k\) is even, \(W-D=H(Y_A+Y_B)\), so the sum of the two polynomials is known. Its \(x\)-degree is \(\max(a,b)\); since \(a+b\) is known, so are both orders. Suppose \(a>b\). In the polynomial of **all** connected sets, those avoiding the new path have degree at most \(a\). Contributions of all nonempty proper intervals are known from \(Y_A+Y_B\), by the same interval count. We therefore know \(x^kY_AY_B\) in every degree above \(a\).

This much of the product suffices. For a competing pair with the same sum and ordered degrees, write its factors as \(Y_A+Q,Y_B-Q\), where \(\deg_x Q\le b\). If \(Q\ne0\), the product changes by \(Q(Y_B-Y_A-Q)\), of degree exactly \(\deg_x Q+a\). After multiplication by \(x^k\) the change is visible above degree \(a\), a contradiction. Thus the ends agree, proving Theorem 2.

**Limit of the method.** The word “exactly” in Theorem 1 matters: zero exceptions cannot simply be included in a theorem about the generalized degree polynomial. Liu and Tang give nonisomorphic trees with equal generalized degree polynomials and prove that equality persists when leaves are attached to make every original vertex have the same sufficiently large degree \(d\). Choose \(d\equiv1\bmod m\). The augmented trees then have **no** exceptional vertices and remain nonisomorphic, since deleting their leaves recovers the originals. This is an obstruction to the intermediate invariant, **not** a counterexample for \(X_T\). I do not resolve whether two nonisomorphic trees can have the same chromatic symmetric function. ([arxiv.org](https://arxiv.org/pdf/2411.18972))