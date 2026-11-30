```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Girth at least 9 suffices for connected vertex-transitive cubic graphs of order 2p^m with p ≥ 5 prime, and odd girth greater than 11 suffices, sharply, for all generalized Petersen graphs.",
  "would_publish": true,
  "caveats": "The unrestricted Pentagon problem remains open; the ordinary-girth and odd-girth results concern different graph classes.",
  "status_check": "open",
  "status_sources": [
    "Matt DeVos and Robert Šámal, High-girth cubic graphs are homomorphic to the Clebsch graph, arXiv:math/0602580, DOI 10.1002/jgt.20580",
    "Hamed Hatami, Random cubic graphs are not homomorphic to the cycle of size 7, arXiv:math/0701013",
    "Mohammad Ghebleh, Theorems and computations in circular colourings of graphs, Simon Fraser University PhD thesis (2007), Theorem 5.4 and Proposition 5.5, OCLC 1127785902",
    "Christian Schmidt, Nils-Eric Guenther and Lenka Zdeborová, Circular Coloring of Random Graphs: Statistical Physics Investigation, arXiv:1605.06945",
    "Amir Daneshgar and Meysam Madani, On the odd girth and the circular chromatic number of generalized Petersen graphs, arXiv:1501.06551, DOI 10.1007/s10878-016-0013-0",
    "Reza Naserasr, Cyril Pujol and Lujia Wang, Winding number and circular coloring, arXiv:2606.25644"
  ],
  "new_relative_to": "Daneshgar–Madani, Corollary 4, proved odd-pentagonality for two arithmetic subclasses of generalized Petersen graphs. I remove the arithmetic restrictions and give the sharp odd-girth cutoff. Separately, for the stated vertex-transitive orders I obtain a map to C_p itself at ordinary girth 9."
}
```

## Phase 1 — Status

**I found no resolution or post-review advance for the unrestricted problem through November 30, 2026.** I searched for “Nešetřil pentagon problem/conjecture,” “high-girth cubic graphs homomorphism \(C_5\),” and the circular-chromatic-number formulation, including date-restricted arXiv searches after May 8, 2026, title and citation searches for DeVos–Šámal and Hatami, and searches for AI-produced proofs. I also checked the `openai/math` manuscript overview. Two recent hits worth distinguishing were Naserasr–Pujol–Wang on winding-number obstructions and Jason Davies’s AI-assisted work on the complexity of mapping to an input odd cycle. Neither gives the required universal map to the fixed target \(C_5\). ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

The verified general positive result is DeVos–Šámal, Theorem 1.3: maximum degree three and girth at least 17 suffice for a map to the **Clebsch graph**. Hatami’s negative result concerns \(C_7\), not \(C_5\). Schmidt–Guenther–Zdeborová give statistical-physics and numerical evidence on random graphs, not a proof for all graphs. An important omission from the supplied review is Ghebleh’s Proposition 5.5: **any universal girth threshold must be at least 10**. His Theorem 5.4 also shows that arbitrarily large *odd* girth alone does not suffice for general cubic graphs. ([arxiv.org](https://arxiv.org/pdf/math/0602580))

The starting point for the second result below is a more specific question. Daneshgar and Madani conjectured that sufficiently large odd girth suffices for **generalized Petersen graphs**, and proved it for two subclasses in Corollary 4. These graphs have ordinary girth at most eight, so settling that question is distinct from settling Nešetřil’s. ([link.springer.com](https://link.springer.com/article/10.1007/s10878-016-0013-0))

## Phase 2 — Two partial results

### 1. A class with unbounded ordinary girth

**Theorem 1.** Let \(p\ge5\) be prime. If \(G\) is a connected vertex-transitive cubic graph on \(2p^m\) vertices and has girth at least \(9\), then
\[
G\longrightarrow C_p\longrightarrow C_5.
\]
The girth bound \(9\) cannot be lowered uniformly over these orders.

**Proof.** An automorphism of order \(p\) fixing a vertex must fix its three neighbors individually. Repeating this argument and using connectedness, it fixes the whole graph. Thus \(p\) does not divide the order of a vertex stabilizer. By orbit–stabilizer, a Sylow \(p\)-subgroup \(P\) of \(\operatorname{Aut}(G)\) has order \(p^m\) and acts freely, with two vertex orbits. This two-orbit description is the familiar bi-Cayley setup; compare Zhou–Feng, Lemma 9. ([combinatorics.org](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v23i3p34/pdf/))

Each orbit induces a regular graph on an odd number of vertices, so its internal degree is even. The two internal degrees agree by counting edges between the orbits. If they are zero, \(G\) is bipartite and the result follows. Otherwise they are two, and the edges between the orbits form a perfect matching.

Choose matched representatives. Label the vertices \(x_0,x_1\) for \(x\in P\), with edges
\[
x_0x_1,\qquad x_0(xa)_0,\qquad x_1(xb)_1. \tag{1}
\]
Indeed, within each orbit the two steps form an inverse pair, since \(P\) has odd order. Connectedness gives \(P=\langle a,b\rangle\).

Here is where girth enters. If \(a,b\) commute, take the four steps \(a,b,a^{-1},b^{-1}\), changing layers by a matching edge after each step. This is a closed nonbacktracking walk of length eight, contrary to the girth assumption. Hence \(P\) is noncyclic.

By the Burnside basis theorem, the images of \(a,b\) form a basis of \(P/\Phi(P)\cong\mathbb F_p^2\): they generate, but neither alone can generate \(P\). Consequently there is a homomorphism \(\lambda:P\to\mathbb F_p\) with \(\lambda(a)=\lambda(b)=1\). ([webhomes.maths.ed.ac.uk](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/cohnalg3.pdf)) Now set
\[
f(x_0)=\lambda(x),\qquad f(x_1)=\lambda(x)+1.
\]
Every edge in (1) changes the value by \(\pm1\), proving \(G\to C_p\). Finally, traversing \(C_5\) once and adding \((p-5)/2\) backtracks gives a closed walk of length \(p\), hence \(C_p\to C_5\). Sharpness follows from the example below. \(\square\)

This is not a bounded-odd-cycle-transversal case in disguise. Fix \(p\ge5\) and arbitrary \(R\ge9,r\ge1\). The free group \(F(a,b)\) is residually a finite \(p\)-group, so by intersecting finitely many kernels we get a normal subgroup of \(p\)-power index excluding every nonempty reduced word of length at most \(R\). Intersect it also with its image under \(a\leftrightarrow b\) and with the kernel of the natural map to \((\mathbb Z/p^r)^2\). Call the resulting quotient \(P\). ([webhomes.maths.ed.ac.uk](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/cohnalg3.pdf))

Graph (1) for this \(P\) is vertex-transitive: left translations act on each layer and the generator swap exchanges the layers. Erasing the matching edges from a simple cycle reads a nonempty freely reduced relation: within a layer an immediate reversal would retrace an edge, and crossing layers changes the generator. Thus the girth exceeds \(R\). Moreover, the first layer contains \([P:\langle a\rangle]\ge p^r\) disjoint odd cycles, since the image of \(\langle a\rangle\) in \((\mathbb Z/p^r)^2\) has index \(p^r\).

### 2. A sharp odd-girth theorem for generalized Petersen graphs

Write \(P(n,k)\) for the generalized Petersen graph with steps \(1\) and \(k\) in its two layers and a matching between equal indices, where \(1\le k<n/2\). Write \(\operatorname{og}(G)=\infty\) for bipartite \(G\).

**Theorem 2.** For every odd \(q\ge5\),
\[
\operatorname{og}(P(n,k))>2q+1
\quad\Longrightarrow\quad
P(n,k)\longrightarrow C_q.
\]
For each \(q\) there is a generalized Petersen graph of odd girth exactly \(2q+1\) that does not map to \(C_q\). In particular, **odd girth at least \(13\) suffices for \(C_5\), and odd girth \(11\) does not.**

The key is an exact criterion. Let \(L\) be a finite-index sublattice of \(\mathbb Z^2\), and put \(A=\mathbb Z^2/L\). Form \(X_L\) on two copies of \(A\), with step \(e_1\) in layer zero, step \(e_2\) in layer one, and matching edges between equal coordinates. For \(P(n,k)\) take
\[
L=\{(x,y):x+ky\equiv0\pmod n\}.
\]
Write \(s(z)=z_1+z_2\).

**Lattice criterion.** For odd \(q\ge5\), \(X_L\to C_q\) if and only if there is a real vector \(w\) satisfying
\[
\|w\|_\infty\le \frac1q,\qquad
w\cdot z\in\mathbb Z,\qquad
w\cdot z\equiv s(z)\pmod2
\quad\text{for every }z\in L. \tag{2}
\]

*Necessity.* Pull a coloring back to the two layers indexed by \(\mathbb Z^2\). Record the change of color along each directed edge as the integer \(+1\) or \(-1\). To move on the ordinary square grid, represent a horizontal step by its layer-zero edge and a vertical step by the three-edge path going to layer one, moving vertically, and returning. The boundary of a grid square then uses eight edges. Its signed sum is even, divisible by \(q\), and of absolute value at most eight. Since \(2q>8\), the sum is zero.

Consequently the signed sums on grid paths are path-independent: exchanging two perpendicular steps uses a square, and deleting a backtrack changes nothing. Integration gives an integer height on layer zero; extending it along the matching edges gives the prescribed increments on layer one as well.

For \(z\in L\), translation by \(z\) changes height by a constant \(T(z)\), independent of the starting vertex, since all edge increments are \(L\)-periodic. This defines a homomorphism \(T:L\to q\mathbb Z\). Its parity is \(s(z)\), since both kinds of grid step are represented by odd-length paths. Extend \(T/q\) linearly to \(w\cdot z\) on \(\mathbb R^2\). Choose \(N>0\) with \(Ne_1,Ne_2\in L\). Traveling \(N\) edges in layer zero gives \(|T(Ne_1)|\le N\); traveling in layer one gives \(|T(Ne_2)|\le N\). This proves (2), including the parity condition because \(q\) is odd.

*Sufficiency.* Put \(\theta=((1,1)-w)/2\). Then \(\theta\cdot L\subseteq\mathbb Z\), so
\[
c(z)=-2\lfloor q\,\theta\cdot z\rfloor\pmod q
\]
is well-defined on \(A\). For \(j=1,2\), the quantity \(q\theta_j\) lies between the consecutive integers \((q-1)/2\) and \((q+1)/2\). A step \(e_j\) therefore changes \(c\) by \(\pm1\bmod q\). Color \(z_0\) by \(c(z)\) and \(z_1\) by \(c(z)+1\). This proves the criterion.

For instance, for \(P(n,k)\) the criterion for \(C_5\) is just an \(n\)-residue test: **some \(t\bmod n\) must have both \(t\) and \(kt\), in least nonnegative residues, in \([2n/5,3n/5]\)**. Indeed, \(\theta\bmod\mathbb Z^2\) is a character of \(A=\mathbb Z_n\), determined by \(t/n\).

**The quantitative bound.** Say \(z\in L\) is odd if \(s(z)\) is odd, and let \(m\) be the least \(\ell_1\)-norm of an odd vector. If none exists, \(w=0\) already works. Otherwise I claim that the integrality and parity conditions in (2) can be attained with
\[
\|w\|_2\le \frac{2}{m}. \tag{3}
\]

Choose a shortest nonzero Euclidean vector \(u\in L\). It is primitive in \(L\), so complete it to a basis \(u,v\). Subtract a suitable multiple of \(u\) from \(v\) and choose signs so that in orthonormal coordinates
\[
u=(U,0),\qquad v=(d,h),\qquad
0\le d\le U/2,\quad h>0,\quad V:=\|v\|_2\ge U.
\]
Parity and the \(\ell_1\)-norm still refer to the original integer coordinates. Write \(\pi(z)\in\{0,1\}\) for the parity of \(s(z)\).

If \(u\) is odd, prescribe \(w\cdot u=1\) and \(w\cdot v=\pi(v)\). Its orthonormal components are
\[
\frac1U,\qquad \frac{U\pi(v)-d}{Uh}.
\]
Since \(h^2\ge U^2-d^2\ge(U-d)^2\), the second component has absolute value at most \(1/U\). Hence \(\|w\|_2\le\sqrt2/U\le2/m\), using \(m\le\|u\|_1\le\sqrt2 U\).

If \(u\) is even, \(v\) must be odd. Prescribe \(w\cdot u=0\), \(w\cdot v=1\). Now \(\|w\|_2=1/h\), and \(d\le V/2\) gives \(h\ge\sqrt3 V/2\). Since \(m\le\sqrt2 V\), again \(\|w\|_2\le2/m\). Both prescriptions have the correct parity on a basis, hence on all of \(L\). This proves (3).

An odd relation \(z=(x,y)\) gives an odd closed walk of length \(|x|+|y|+2\): travel horizontally, cross the matching, travel vertically, and cross back. Thus \(\operatorname{og}(X_L)\le m+2\) when \(m\) is finite. If the odd girth exceeds \(2q+1\), then the odd integer \(m\) is at least \(2q+1\). By (3),
\[
\|w\|_\infty\le 2/m<1/q.
\]
The lattice criterion proves the positive assertion.

**Sharpness.** Set
\[
D=q^2+(q-1)^2,\qquad k=2q-1,
\]
and consider \(P(D,k)\). Its relation lattice has orthogonal basis
\[
u=(q,q-1),\qquad v=(-(q-1),q):
\]
both satisfy the defining congruence and their determinant is \(D\). The shortest nonzero \(\ell_1\)-norm is \(k\). Indeed, the signed basis vectors attain \(k\), and every other nonzero vector has Euclidean norm at least \(\sqrt{2D}=\sqrt{k^2+1}>k\).

Both individual layers are cycles of length \(D\), since \(k^2=2D-1\). An odd cycle using both layers has an odd, hence nonzero, displacement vector in \(L\); it therefore uses at least \(k\) nonmatching edges and at least two matching edges. The relation \(u\) gives an odd closed walk of length \(k+2\). Thus the odd girth is exactly \(k+2=2q+1\).

If (2) held, \(w\cdot u\) and \(w\cdot v\) would be odd integers of absolute value at most \(k/q<2\). Both must be signs. Orthogonality now gives
\[
w=\frac{\pm u\pm v}{D},\qquad
\|w\|_\infty=\frac{k}{D}>\frac1q,
\]
a contradiction. This proves Theorem 2. \(\square\)

For \(q=5\) the witness is **\(P(41,9)\)**. Its ordinary girth is exactly eight. The commuting-step walk gives the upper bound; a shorter cycle would have zero displacement since every nonzero relation has norm at least nine. To have zero displacement without backtracking requires both signs of each used direction, hence at least two runs in each layer, four matching edges, and four nonmatching edges. Also \(9^2\equiv-1\pmod{41}\), so multiplying indices by \(9\) and exchanging layers is an automorphism. Together with translations this proves vertex transitivity, establishing the sharpness claimed in Theorem 1.

**Gap to the original problem.** The first theorem uses a two-orbit group action to produce the coloring; the second uses commuting steps to force zero winding on eight-edge walks. Neither structure follows from large girth in an arbitrary cubic graph. In particular, the odd-girth-\(11\) witness is **not** an ordinary-girth-\(11\) obstruction, and no unrestricted threshold follows from these arguments.