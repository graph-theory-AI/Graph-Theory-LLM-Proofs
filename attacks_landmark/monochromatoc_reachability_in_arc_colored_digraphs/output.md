```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For every finite k-arc-colored digraph with claw-free underlying graph, there is a union of O(2^k k^2) stable sets that every vertex reaches by a monochromatic path of length at most two.",
  "would_publish": true,
  "caveats": "Stability is in the underlying graph of the given digraph. The proof also covers a broader bounded-overlap class, but not arbitrary finite digraphs.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Nicolas Bousquet, William Lochet and Stéphan Thomassé, A proof of the Erdős-Sands-Sauer-Woodrow conjecture, arXiv:1703.08123, Conjecture 3 and Theorem 6",
    "Gábor Damásdi and Dömötör Pálvölgyi, Three-chromatic geometric hypergraphs, DOI:10.4171/JEMS/1516, Theorem 10",
    "Pierre Aboulker et al., Decomposing tournaments into comparability graphs, arXiv:2606.07748, Theorem 21",
    "Paul Colinot and Alantha Newman, Elections, Fractional Dichromatic Number and Domination in Tournaments and Digraphs, arXiv:2609.35186v2, Appendix B, Theorem 18"
  ],
  "new_relative_to": "The O(2^k k^2) tournament bound of Colinot–Newman is obtained here for the number of stable sets on all claw-free underlying graphs, without a bound on the global stability number. More generally, bounded stability is needed only within the members of a bounded-overlap edge cover."
}
```

## Phase 1 — Status as of November 30, 2026

**There is a post-review advance for tournaments, but I found no resolution for general finite digraphs.** Colinot and Newman, arXiv:2609.35186v2, revised November 16, 2026, prove in Appendix B, Theorem 18, that \(O(2^k k^2)\) vertices suffice in a \(k\)-arc-colored tournament. They credit GPT-Astra with the fixed-point proof. Their paths go *from* the selected set; reversing all arcs gives the absorbing version here. This improves the \(O(k^{k+2}\log(2k))\) bound of Bousquet, Lochet and Thomassé (BLT). BLT explicitly distinguish their tournament theorem from their general Conjecture 3 and give the bounded-stability extension. ([arxiv.org](https://arxiv.org/abs/2609.35186))

I searched under both the monochromatic-path and union-of-quasi-orders formulations, checked papers citing BLT, and checked the November 24 OpenAI math overview. Two nearby results do not remove the completeness hypothesis: Damásdi–Pálvölgyi’s Theorem 10 gives multiple, color-coordinated witnesses in complete multidigraphs, and Aboulker et al.’s Theorem 21 concerns domination in tournaments covered by partial orders. Targeted searches for claw-free underlying graphs and line graphs did not turn up the result below. ([ems.press](https://ems.press/content/serial-article-files/52513))

## Phase 2 — A bounded-overlap theorem

Let \(G\) be the underlying undirected graph of a finite digraph \(D\). A **bag** is a subset of \(V(G)\). Say a family \(\mathcal B\) covers \(G\) if every vertex belongs to a bag and the ends of every edge belong to a common bag.

**Theorem.** Suppose \(\mathcal B\) covers \(G\), each vertex belongs to at most \(r\) bags, and \(\alpha(G[B])\le a\) for each \(B\in\mathcal B\). For every \(k\)-coloring of the arcs of \(D\), there is a set \(S\) such that
\[
\chi(G[S])=O_{a,r}(2^k k^2)
\]
and every vertex has a monochromatic directed path of length at most two to \(S\). Length zero is allowed for vertices in \(S\).

In particular, **all claw-free underlying graphs satisfy the conclusion with an absolute implied constant**: they admit such a cover with \(a=r=2\), as shown below. This is not a bounded-stability case in disguise. For example, \(L(K_{m,m})\) is claw-free and has both a stable set and a clique of size \(m\), given respectively by a perfect matching and a star of \(K_{m,m}\).

The difficulty in passing from one bag to many is that a bag can receive vertices selected by arbitrarily many *other* bags. The proof controls these incoming selections at the same time as it controls which vertices still need a monochromatic path. The length-two observation itself is not new for tournaments; Bousquet explicitly noted it for the BLT argument. ([perso.liris.cnrs.fr](https://perso.liris.cnrs.fr/nbousquet/Slides/essw_birmingham.pdf))

### 1. Finding two steps of the same color

Write
\[
P_i(v)=\{v\}\cup\{u:v\to u\text{ is an arc of color }i\}.
\]
For each nonempty \(U\subseteq V(D)\), there is a nonnegative weight \(w_U\), supported on \(U\), such that
\[
w_U(B)\le 1\quad(B\in\mathcal B),\qquad
w_U\Bigl(\bigcup_iP_i(v)\Bigr)\ge \frac1{2a}\quad(v\in U). \tag{1}
\]
Indeed, fractional domination by stable sets, applied with arcs reversed, gives a random stable set \(I\subseteq U\) that meets the closed out-neighborhood of each \(v\in U\) with probability at least \(1/2\). Take \(w_U(u)=\Pr(u\in I)/a\); the bag bound follows from \(|I\cap B|\le a\). The fractional domination fact is the stable-set linear program of Harutyunyan, Le, Newman and Thomassé, Lemmas 2.2–2.3. ([combinatorics.org](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v25i3p32/pdf/))

Put \(\eta=(2^{k+1}ark)^{-1}\). We claim there is **one** weight \(x\), with \(x(B)\le1\) for every bag, having the following property. Define
\[
T_i=\{b:\text{some bag }A\ni b\text{ satisfies }x(A\cap P_i(b))\ge\eta\}.
\]
Then for each vertex \(c\) there are a color \(i\) and a bag \(B\ni c\) such that
\[
x\bigl(B\cap P_i(c)\cap T_i\bigr)\ge\eta. \tag{2}
\]
Thus \(c\) has substantial weight of possible intermediates, each of which in turn has substantial weight of possible endpoints **in the same color**.

To prove the claim, process states \(J\subseteq[k]\) in increasing order of size. Start every vertex in state \(\varnothing\). Let \(U_J\) be all vertices arriving in state \(J\), and use \(w_J=w_{U_J}\), or zero if \(U_J\) is empty. For each \(v\in U_J\), choose \(i\) and \(B\ni v\) with
\[
w_J(B\cap P_i(v))\ge \frac1{2ark}. \tag{3}
\]
This is possible by (1): the at most \(rk\) sets in question cover the closed out-neighborhood of \(v\). If \(i\notin J\), send \(v\) to \(J\cup\{i\}\); otherwise stop \(v\) with the chosen \(i,B\). Every vertex stops.

Set \(x=2^{-k}\sum_J w_J\). If \(i\in J\), **every** \(b\in U_J\) belongs to \(T_i\): at some earlier state it was sent onward using color \(i\), and that state’s weight in (3) contributes to \(x\). This is why histories can be merged by the *set* of colors seen, rather than kept separately for every ordering. When \(c\) stops, its color \(i\) belongs to \(J\), and \(w_J\) is supported on \(U_J\subseteq T_i\). Hence (3) implies (2). The bag bound on \(x\) follows by averaging.

### 2. Choosing endpoints without overloading a bag

For every \(b\in T_i\), make a request \(j=(b,i)\), of weight \(y_j=x(b)/k\). Assign it to one bag \(A\ni b\) witnessing \(b\in T_i\). Its acceptable endpoints are \(A\cap P_i(b)\). For every bag \(B\),
\[
\sum_{j=(b,i):\,b\in B}y_j\le x(B)\le1. \tag{4}
\]
We will choose endpoints so that, in every bag \(B\), the total weight of failed requests **based** in \(B\) is less than \(\eta/k\). By (2), this will suffice.

Put
\[
\delta=\frac{\eta}{16rk},\qquad
t=\left\lceil\eta^{-1}\log(1/\delta)\right\rceil .
\]
In each bag \(A\), sample \(t\) times independently, giving \(u\in A\) probability \(x(u)\) per draw and giving a dummy the remaining probability. Let \(M_A\) be the set of distinct sampled vertices, discarding the dummy. A request assigned to \(A\) fails if \(M_A\) misses its acceptable endpoints; this has probability at most \(e^{-\eta t}\le\delta\).

By (4), the expected total failed weight assigned to \(A\) is at most \(\delta\). **Condition the choice in \(A\)** on this weight being at most \(2\delta\). The event has probability at least \(1/2\). Under the conditioned law, each assigned request fails with probability at most \(2\delta\), and each \(u\in A\) is selected with probability at most \(2t x(u)\).

For a bag \(B\), track two totals:
\[
L_B=\sum_A |M_A\cap B|,\qquad
E_B=\sum_{\substack{j=(b,i):\,b\in B\\ j\text{ fails in its assigned bag}}}y_j.
\]
Their expectations satisfy
\[
\mathbb E L_B\le 2tr\,x(B)\le 2tr,\qquad
\mathbb E E_B\le 2\delta.
\]
The first inequality uses the overlap bound on each potential endpoint, not a bound on the number of bags intersecting \(B\).

We now round the conditioned choices. A single possible outcome in bag \(A\) contributes at most \(rt\) to \(\sum_B L_B\). It contributes at most \(2r\delta\) to \(\sum_B E_B\), because its total failed weight is at most \(2\delta\) and each failed request is based in at most \(r\) bags. Thus, in the coordinates \(L_B/(rt)\) and \(E_B/(2r\delta)\), each possible outcome is a nonnegative vector of \(\ell_1\)-norm at most \(2\).

Here is the rounding fact needed: **from each of finitely many groups of such vectors, one can choose one vector so that each coordinate of the sum exceeds its fractional expectation by at most \(4\)**. To see this, start with the option probabilities as fractional variables. If \(n>0\) variables are strictly fractional, they occur in at most \(n/2\) groups, since each active group has at least two. Preserve those group sums. Also preserve each coordinate whose sum of coefficients over the fractional variables is greater than \(4\). There are strictly fewer than \(n/2\) such coordinates, since the total coefficient sum is at most \(2n\). There is therefore a nonzero direction preserving all these equalities; move until a variable reaches \(0\) or \(1\), and freeze it. Once a coordinate ceases to be preserved, its remaining coefficients sum to at most \(4\), so all its subsequent change is at most \(4\). Iteration proves the fact.

Consequently there is a simultaneous choice with, for every \(B\),
\[
L_B\le 6rt,\qquad E_B\le 2\delta+8r\delta<\eta/k. \tag{5}
\]
Take \(S=\bigcup_A M_A\). For \(c\), choose \(i,B\) from (2). The requests \((b,i)\) with \(b\in B\cap P_i(c)\cap T_i\) have total weight at least \(\eta/k\). By (5), one of them succeeds. For that \(b\), there is \(s\in S\cap P_i(b)\). Hence \(c\) reaches \(s\) in at most two color-\(i\) steps.

Finally, \(|S\cap B|\le6rt\). Every neighbor in \(S\) of a vertex \(s\in S\) shares one of its at most \(r\) bags. Thus \(G[S]\) has maximum degree at most \(r(6rt-1)\), and greedy coloring gives
\[
\chi(G[S])\le 6r^2t=O_{a,r}(2^k k^2).
\]
This proves the theorem.

### 3. Why the theorem applies to every claw-free graph

Choose a **maximum** stable set \(I\) of \(G\). Use \(N[z]\) as a bag for each \(z\in I\). These bags have stability number at most two by claw-freeness, and cover every vertex. A vertex outside \(I\) has either one or two neighbors in \(I\). If it has two, every edge incident to it is already covered: a neighbor outside both corresponding bags would form the third leaf of a claw.

It remains to cover edges between vertices with **different unique** neighbors in \(I\). Label each uniquely neighbored vertex by that neighbor, and form a graph \(H\) on these vertices using just the edges between different labels. Add each component of \(H\) as one bag. A single label class is a clique in \(G\), since otherwise its label in \(I\) could be replaced by two nonadjacent vertices. Hence a component meeting at most two labels has stability number at most two. A component meeting at least three labels is a clique in \(G\), by the free-dissimilarity graph theorem of Nobili and Sassano, Theorem 2.1; its hypotheses here are exactly claw-freeness and maximality of \(I\). ([arxiv.org](https://arxiv.org/pdf/1501.05851))

Every vertex now belongs to at most two bags: a vertex with two neighbors in \(I\) acquired no component bag, and a uniquely neighbored vertex acquired only one. This proves the promised \(a=r=2\) cover.

**Remaining gap.** The cover hypothesis is not automatic. In an induced star with \(m\) leaves, the bags containing its center must together contain all \(m\) leaves, so necessarily \(m\le ar\). Stars themselves are not counterexamples; they show exactly why the cover-and-round argument cannot give a bound depending only on \(k\) for arbitrary underlying graphs.