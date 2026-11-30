```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For every ε > 0 and all sufficiently large d, every matching of at most (1/8 − ε)d² edges in Q_d extends to a Hamiltonian cycle; I also obtain extension in every dimension for matchings leaving at most four vertices uncovered.",
  "would_publish": true,
  "caveats": "The unrestricted conjecture remains open. Neither stated result relies on the provisional MathRSI computations; a further improvement discussed at the end does.",
  "status_check": "partially_advanced",
  "status_sources": [
    "MathRSI / LIS Research Group, Ruskey–Savage Q7: every matching extends, working proof R7 dated 2026-11-19, lisresearchgroup/math-rsi, case-studies/ruskey-savage-q7; no arXiv id or DOI located",
    "Huazhong Lü and Tingzeng Wu, On the Complexity of Extending Prescribed Linear Forests to Hamiltonian Cycles in Hypercubes, arXiv:2611.11476",
    "Jiří Fink and Vojtěch Hotmar, Matchings with Five Directions in Hypercubes Extend to Hamilton Cycles and Paths with Prescribed Ends, arXiv:2501.19029",
    "Jiří Fink and Torsten Mütze, Matchings in Hypercubes Extend to Long Cycles, arXiv:2401.01769, DOI 10.1137/24M1670093",
    "Tomáš Dvořák and Jiří Fink, Gray codes extending quadratic matchings, DOI 10.1002/jgt.22371"
  ],
  "new_relative_to": "The unrestricted-direction cardinality guarantee of Dvořák–Fink is d²/16 + d/4. The bound here doubles its asymptotic leading coefficient, from 1/16 to 1/8."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no resolution in all dimensions**, but there is a significant post-review claim. The MathRSI project reports a working proof for **every matching of \(Q_7\)**, accepted internally on November 19, 2026. It also reports the \(Q_6\) free-root path result, which, with Fink–Hotmar’s lifting theorem, gives the cycle result for matchings using at most six directions in arbitrary dimension. The project distinguishes the \(Q_7\) cycle theorem from the still-open seven-direction lifting problem. It also states that some certificates for earlier stages are absent from the public lightweight package and that the full chain was not replayed end to end. I therefore treat these as **provisional fixed-dimensional advances**, not as a resolution or as inputs to the proof below. ([raw.githubusercontent.com](https://raw.githubusercontent.com/lisresearchgroup/math-rsi/main/case-studies/ruskey-savage-q7/README.md))

I searched for the conjecture by name, for papers citing Fink–Mütze and Fink–Hotmar, for six-, seven-, and eight-dimensional results, and for AI-assisted proofs. I checked the `openai/math` overview and found no Ruskey–Savage result there. A recent citing paper, Lü–Wu, arXiv:2611.11476, proves NP-completeness for prescribed spanning linear forests; its §6 explicitly explains why the reduction does **not** apply to matchings. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

For the attack, the important omission from the supplied review is the **Hamiltonian**, not just long-cycle, bound of Dvořák–Fink: \(|M|\le d^2/16+d/4\). This is the asymptotic cardinality bound I improve. Fink–Mütze’s \(2/3\) theorem concerns a different parameter: the length guaranteed without any restriction on \(|M|\). ([researchgate.net](https://www.researchgate.net/publication/326062814_Gray_codes_extending_quadratic_matchings?_sg=tCs5EgUwQ4iIsYBeLbHwu39xtEtc33bJL3IrNNRcC6FREDhpPzUu7zKLoaQZ-bAjACqAKRnGSa-Up1I))

## Phase 2 — Two extension results

**Theorem.** Let \(M\) be a matching of \(Q_d\), \(d\ge2\). Each of the following suffices for \(M\) to lie on a Hamiltonian cycle.

1. **Sparse case:** For any fixed \(\varepsilon>0\), \(d\) is sufficiently large and
   \[
   |M|\le (1/8-\varepsilon)d^2.
   \]
2. **Dense case:** \(M\) leaves at most four vertices uncovered.

The connection between the two parts is useful: the dense case, proved for a stronger class of prescribed edges, gives a local extension theorem in \(Q_6\). That local theorem is what improves the sparse bound.

Write \(K(Q_r)\) for the complete graph on the cube vertices. Call an edge **short** if it is an edge of \(Q_r\). An extension of a prescribed matching \(P\subseteq K(Q_r)\) must retain \(P\) and use **only short edges** outside \(P\). A **hole** is a vertex not covered by \(P\).

### 1. A gluing lemma

Partition the vertices into subcubes \(B\). Put \(S_B=V(P)\cap B\), and prescribe a target set \(T_B\) with \(S_B\subseteq T_B\subseteq B\). Suppose:

- each \(S_B\) has even size, and **every** perfect pairing of \(S_B\) extends to a cycle on exactly \(T_B\) using only short additional edges inside \(B\);
- the graph on the blocks, joining two blocks when an edge of \(P\) runs between them, is connected.

Then \(P\) extends to one cycle on \(\bigcup_B T_B\), using only short intrablock edges outside \(P\). This is the subcube gluing argument used for prescribed matchings; the target sets allow us to specify vertices that must be omitted. ([onlinelibrary.wiley.com](https://onlinelibrary.wiley.com/doi/abs/10.1002/jgt.22371))

**Proof.** Induct on the number of blocks. Remove a leaf \(B\) of a spanning tree of the block graph. The number of prescribed edges leaving \(B\) is positive and even: it equals \(|S_B|\) minus twice the number of internal prescribed edges. Pair their endpoints outside \(B\) arbitrarily, replacing the crossing edges temporarily. The remaining block graph is connected and its covered sets are unchanged, so induction gives one cycle outside \(B\).

Deleting the temporary pairs cuts this cycle into disjoint paths. Reattaching the original crossing edges gives paths whose endpoints pair the crossing endpoints in \(B\). These pairs and the original internal edges of \(B\) form a perfect pairing of \(S_B\). Take the promised cycle on \(T_B\) and expand its boundary pairs into the actual paths. Their interiors are disjoint and cover all the outside target vertices, so the result is a single cycle. \(\square\)

### 2. The four-hole lemma

I will prove the following stronger dense statement: **if \(r\ge6\), every matching of \(K(Q_r)\) with at most two holes of each parity, and equally many of each, extends to a Hamiltonian cycle by short edges.**

The input from Fink–Mütze is this consequence of their Theorem 8 and Lemma 13:

> If \(r\ge5\) and a matching of \(K(Q_r)\) has exactly two holes \(x,v\) of the same parity, it extends to a cycle on exactly \(V(Q_r)\setminus\{x\}\).

Indeed, a half-layer in direction \(i\) covers one parity on one side of the \(i\)-cut and the other parity on the other side. If that cut separates \(x,v\), neither half-layer can belong to the matching. If it does not, \(v\) is a second hole on the side containing \(x\). Thus condition (H) of Theorem 8 holds with \(x\) forbidden. The resulting cycle must visit \(v\): otherwise its nonprescribed edges would be a short perfect matching on a vertex set with unequal parity classes. ([tmuetze.de](https://tmuetze.de/papers/match.pdf))

With no holes, use Fink’s perfect-matching theorem. With one even hole \(u\) and one odd hole \(v\), choose a neighbor \(x\ne v\) of \(u\). Replace the prescribed edge \(xp\) at \(x\) by \(up\). The new holes \(x,v\) have the same parity. Take the cycle omitting \(x\), and expand \(up\) to \(u,x,p\). This two-hole argument is also present, in stronger path form, in MathRSI’s November 1 note `GENERAL_NEAR_PERFECT`; I do not count it as new. ([tmuetze.de](https://tmuetze.de/papers/match.pdf))

Now let the holes be even \(u_1,u_2\) and odd \(v_1,v_2\). If two holes are adjacent, add their short edge and use the two-hole result. Hence assume the holes are independent.

Split the cube along a coordinate separating \(v_1,v_2\), into halves \(A,B\). We will choose a neighbor \(x_i\) of each \(u_i\), one \(x_i\) in each half. Both are covered, by independence. In the prescribed matching, **simultaneously replace the vertex label \(x_i\) by \(u_i\)** for \(i=1,2\). This produces a matching \(P'\) whose holes are \(x_1,x_2,v_1,v_2\), all odd. We need \(P'\) to have a crossing edge. Here are all the choices needed to ensure this.

- If \(u_1,u_2\) are in opposite halves and \(P\) has a crossing edge, choose each \(x_i\) in the same half as \(u_i\). Crossing status is unchanged.
- If \(u_1,u_2\) are in opposite halves and \(P\) has no crossing edge, choose both \(x_i\) across the cut from \(u_i\). They belong to different internal edges of \(P\); both edges become crossing edges.
- If both even holes are in \(A\), then \(A\) has three original holes, so the number of crossing edges of \(P\) is odd. Move one label across the cut and the other within \(A\). If there was just one crossing edge, choose the across-cut neighbor different from its endpoint in \(B\): the two candidates are distinct. That crossing survives. If there were at least three crossings, changing the side of just one label cannot destroy them all. The case with both holes in \(B\) is symmetric.

Each half now has two same-parity holes, one \(x_i\) and one \(v_j\). In each half prescribe the target consisting of **every vertex except its \(x_i\)**. The same-parity consequence above applies to every pairing of the covered vertices. The gluing lemma therefore gives one cycle extending \(P'\) and omitting exactly \(x_1,x_2\).

Undo the substitutions on their prescribed edges by inserting \(u_i x_i\) before the original edge at \(x_i\). If \(x_1x_2\) itself was prescribed, the single edge \(u_1u_2\) expands to \(u_1,x_1,x_2,u_2\). Thus even this case restores every prescribed edge and inserts each omitted vertex exactly once. This proves the stronger dense statement. For ordinary cube matchings in dimensions \(2\) through \(5\), the result follows from the known full extension theorem there. ([arxiv.org](https://arxiv.org/pdf/2501.19029))

### 3. A local extension theorem in \(Q_6\)

**Lemma.** Every matching \(P\subseteq K(Q_6)\) of at most 12 edges whose covered set is balanced between the two parities extends to a Hamiltonian cycle by short edges.

**Proof.** Put \(b=|P|\). Delete the \(b\) covered vertices of each parity, leaving a bipartite graph \(R\) with \(m=32-b\) vertices per side. It suffices to find a matching in \(R\) leaving at most two vertices unmatched on each side: adding it to \(P\) lets us apply the four-hole lemma.

Suppose no such matching exists. By the deficiency form of Hall’s theorem, there is a set \(S\) on one side with \(|S|-|N_R(S)|\ge3\). By taking an inclusion-minimal such set we get equality. The set \(T\) of vertices on the opposite side outside \(N_R(S)\) also has deficiency at least three, and
\[
|S|+|T|=m+3\le35.
\]
The smaller of \(S,T\), say \(U\), thus has size between 3 and 17.

Vandenbussche–West’s neighborhood bound, Theorem 2.4 with \(d=6,k=3\), gives
\[
|N_{Q_6}(U)|-|U|\ge 3(6-3)+\binom22=10
\qquad (3\le |U|\le20).
\]
At most \(b\le12\) of these neighbors were deleted. Hence \(|N_R(U)|\ge |U|-2\), a contradiction. \(\square\) ([dwest.web.illinois.edu](https://dwest.web.illinois.edu/pubs/hypmat.pdf))

### 4. From light six-dimensional faces to one Hamiltonian cycle

Partition \(Q_d\), \(d\ge8\), into parallel six-dimensional faces, called fibers. I claim that it suffices for **every fiber to contain at most 11 endpoints of \(M\)**. Edges of \(M\) may run between fibers in arbitrarily many directions.

Use the six free bits as labels within every fiber, and take label parity using only those bits. An edge between two fibers has the same label at both ends. For neighboring fibers \(B,C\), let \(a_{BC},b_{BC}\) count prescribed edges between them of even and odd label, respectively. Add short edges of the deficient label parity until the two counts agree.

To see that these additions are possible, let \(\ell_B\) be the number of original matching edges internal to \(B\). The planned final number of used labels of **each** parity in \(B\) is
\[
q_B=\ell_B+\sum_C\max(a_{BC},b_{BC})
\le |V(M)\cap B|\le11.
\]
At any greedy step there are 32 candidate labels of the requested parity, and at most \(11+11\) are blocked at the two fibers together. Thus the augmented edges still form a matching.

Next take a Hamiltonian cycle of the quotient cube \(Q_{d-6}\). On its successive links add one crossing edge, alternating even and odd labels. The cycle has even length, so each fiber gains one endpoint of each parity. The same availability count permits the additions. The block graph is now connected, and the covered set in each fiber has at most 12 vertices of each parity, with the two numbers equal.

Every pairing of such a covered set has at most 12 edges. The local \(Q_6\) lemma and the gluing lemma give a Hamiltonian cycle extending the augmented matching, hence \(M\). This is where the dense result enters the sparse proof: ordinary matching extension in \(Q_6\) alone would not suffice, because the pairing returned by a neighboring block can contain long or same-parity edges.

### 5. Finding the six directions

Let \(W=V(M)\), viewed as a family of subsets of \([d]\). Down-compress it in individual coordinates: replace \(X\ni i\) by \(X\setminus\{i\}\) whenever the latter is absent. Repeating gives a hereditary family \(\mathcal F\) of the same size.

For any fixed free-coordinate set \(D\), compression **cannot decrease the maximum occupancy** of a \(D\)-fiber. A compression in \(D\) preserves all fiber sizes. A compression outside \(D\) replaces the patterns in two corresponding fibers by their union and intersection; the union is at least as large as either old fiber. In the final hereditary family the heaviest \(D\)-fiber is the one with all outside bits zero. It is therefore enough to find six coordinates \(D\) with \(|\mathcal F\cap 2^D|\le11\).

Form a graph \(G\) on \([d]\) whose edges are the two-element members of \(\mathcal F\). Suppose \(\overline G\) contains \(K_{2,2,2}\), and take its six vertices as \(D\). A member of \(\mathcal F\) contained in \(D\) cannot meet two different parts: by heredity it would contain a pair that is an edge of \(\overline G\). Consequently
\[
|\mathcal F\cap 2^D|\le 1+6+3=10.
\]
These six directions satisfy the required occupancy bound for the **original** matching.

In particular, writing \(\operatorname{ex}(d,H)\) for the Turán number, we have proved the finite sufficient condition
\[
\boxed{\quad 2|M|\le \binom d2-\operatorname{ex}(d,K_{2,2,2}),\qquad d\ge8.\quad}
\]
Indeed, for nonempty \(W\), the compressed family contains the empty set, so \(e(G)<|\mathcal F|=2|M|\). The displayed condition forces \(e(\overline G)>\operatorname{ex}(d,K_{2,2,2})\). Finally, Erdős–Stone gives \(\operatorname{ex}(d,K_{2,2,2})=(1/4+o(1))d^2\), proving the claimed \(1/8-\varepsilon\) matching bound. ([combinatorica.hu](https://combinatorica.hu/~p_erdos/1946-08.pdf))

### What the provisional computation would change

There is a concrete reason to audit one particular MathRSI claim: **every balanced matching of \(K(Q_5)\)**, not merely every ordinary matching of \(Q_5\), is reported to extend by short edges. ([raw.githubusercontent.com](https://raw.githubusercontent.com/lisresearchgroup/math-rsi/main/plugins/hypercube-hamilton/archive/q7/source/research/seven_directions/Q6_BALANCED_EIGHT_TEN_CYCLES.md))

If that finite result is accepted, the same argument gives **\(1/4-\varepsilon\)** in place of \(1/8-\varepsilon\). Here is the extra deduction. For a nonempty balanced matching of \(b\le16\) edges in \(K(Q_6)\), split along any coordinate crossed by a prescribed edge. If one half has \(a\) covered even and \(c\) covered odd vertices, with \(a\ge c\) after naming the colors, at least
\[
16-c-(b-a)\ge a-c
\]
short crossing edges are free in the orientation needed to balance the halves. Add \(a-c\) of them. The claimed \(K(Q_5)\) result and gluing then handle this matching. Thus the local capacity in §3 would rise to 16, and §4 would permit 15 initial endpoints per fiber, since \(2\cdot15<32\). In §5 it would now suffice to find \(K_{3,3}\) in \(\overline G\): the two parts support at most \(1+2(2^3-1)=15\) subsets. Since \(\operatorname{ex}(d,K_{3,3})=o(d^2)\), the coefficient follows. ([combinatorica.hu](https://combinatorica.hu/~p_erdos/1946-08.pdf))

I do **not** count this last coefficient as independently established. The unconditional conclusions are the \(1/8-\varepsilon\) bound and the four-hole theorem. They leave matchings of intermediate size, with no restriction on their directions, unresolved.