```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "A correlated tournament completion gives the unrestricted bound β(G) ≤ 2γ(G)/3, improving 0.8616 but not reaching the conjectured 1/2.",
  "would_publish": true,
  "caveats": "The 2/3 bound is proved below, not taken from a refereed source; the original conjecture remains unresolved.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Maria Chudnovsky, Paul Seymour, Blair D. Sullivan, Cycles in dense digraphs, arXiv:math/0702147",
    "Kevin Chen, Sean Karson, Dan Liu, Jian Shen, On the Chudnovsky-Seymour-Sullivan conjecture on cycles in triangle-free digraphs, arXiv:0909.2468, DOI:10.13001/1081-3810.1947",
    "Bin Chen, Jianfeng Hou, Siyue Liu, Feedback edge set in bipartite digraph, arXiv:2609.06462"
  ],
  "new_relative_to": "Theorem 2.5 of Chen–Karson–Liu–Shen gives the unrestricted coefficient 0.8616. The argument below replaces it by 2/3 under the same hypotheses."
}
```

## Phase 1 — Status as of November 30, 2026

I found a post-review advance, but not a resolution. On September 6, 2026, Bin Chen, Jianfeng Hou, and Siyue Liu posted *Feedback edge set in bipartite digraph*. Their Theorem 1.3 gives \(\beta\le\gamma_\times/2\) for **4-free bipartite digraphs**, where \(\gamma_\times\) counts missing pairs **across** the bipartition only. Their Theorem 1.6 improves the coefficient to \(1/3\) for the strong bipartite Turán digraphs in that class. The exclusion of directed 4-cycles and the different missing-pair count are important: this is not the unrestricted CSS conjecture. The paper explicitly identifies that conjecture as open and \(0.8616\) as the best known general coefficient. ([arxiv.org](https://arxiv.org/abs/2609.06462))

I searched the conjecture and paper titles, citations to *Cycles in dense digraphs*, combinations of “3-free”, “feedback arc set”, “nonadjacent”, and “0.8616”, and post-September searches including language-model results. I also checked the OpenAI mathematics overview. I found no later general proof, counterexample, or improved unrestricted coefficient. The comparison point for the attack below is thus Chen–Karson–Liu–Shen, Theorem 2.5, rather than the more recent bipartite theorem. ([arxiv.org](https://arxiv.org/pdf/math/0702147))

## Phase 2 — An unrestricted \(2/3\) bound

**Theorem.** Every finite simple digraph \(G\) with no directed cycle of length at most three satisfies
\[
\boxed{\displaystyle \beta(G)\le \frac23\gamma(G).}
\]
The inequality is strict if \(\gamma(G)>0\).

The proof uses a tournament completion only to choose partitions; none of the added arcs is charged to the feedback set. The new step is to **correlate the orientations of two missing pairs when they have many of the same directed 4-cycles witnessing their missingness**. Independent orientations would have the same single-pair marginals but would not give the overlap estimate below.

### 1. Pivot partitions and their score

Write \(F\) for the set of missing pairs, so \(|F|=\gamma(G)\). In any tournament completion \(T\), a pivot \(v\) gives the ordered partition
\[
L_v=N_T^-(v),\qquad \{v\},\qquad R_v=N_T^+(v).
\]
Let \(b_v\) be the number of **original** arcs from \(R_v\) to \(L_v\), and let \(m_v\) be the number of missing pairs not contained in either \(L_v\) or \(R_v\). It suffices to find a completion and a pivot with \(m_v\ge \tfrac32 b_v\): order the two induced subgraphs recursively and concatenate their orders with \(v\) between them. This is the usual pivot induction; the issue is obtaining the stronger ratio. ([arxiv.org](https://arxiv.org/pdf/0909.2468))

Consider the sum
\[
Z(T)=\sum_v\left(m_v-\tfrac32 b_v\right).
\]
Missing pairs incident with the pivot contribute \(2|F|\) in total. Everything else can be counted on unordered vertex triples. Call their contributions *triple scores*. There are two rules:

- In a **transitive** triple of \(T\), the score is \(1\) if the pair from source to sink is missing in \(G\), and \(0\) otherwise.
- In a **cyclic** triple of \(T\) with \(j\) original arcs, the score is \((3-j)-\tfrac32 j\).

Indeed, in a transitive triple only the middle pivot separates the other two vertices, and their arc is forward. In a cyclic triple every pivot separates the other two, and their arc is backward.

### 2. The auxiliary graph and the random completion

Make an undirected graph \(H\) on \(F\): two missing pairs are adjacent in \(H\) if they are the diagonals of a directed 4-cycle in \(G\).

For \(f=\{v,u\}\), viewed from \(v\), put
\[
K_f=\{x:v\to x\to u\},\qquad
L_f=\{y:u\to y\to v\},
\qquad k_f=|K_f|,\quad \ell_f=|L_f|,\quad s_f=k_f+\ell_f.
\]
Every \(x\in K_f\) and \(y\in L_f\) are nonadjacent: either orientation of \(xy\) would close a directed triangle. Consequently
\[
N_H(f)=\{\{x,y\}:x\in K_f,\ y\in L_f\},\qquad
d_f:=\deg_H(f)=k_f\ell_f. \tag{1}
\]
Changing the endpoint from which \(f\) is viewed exchanges \(k_f,\ell_f\).

Prescribe the marginal probability of orienting \(f\) from \(v\) to \(u\) as
\[
p_f(v)=\frac{1+\delta_f(v)}2,\qquad
\delta_f(v)=\frac{k_f-\ell_f}{3s_f}, \tag{2}
\]
with \(\delta_f(v)=0\) if \(s_f=0\). These marginals agree at the two endpoints since \(\delta_f(u)=-\delta_f(v)\).

Realize them jointly as follows. Give \(F\) a uniformly random priority order. Each \(f\) with \(d_f>0\) chooses its first neighbor \(e\) in \(H\) as its representative. For each possible representative \(e=\{x,y\}\), distinguish one endpoint \(x\) in advance and draw an independent uniform \(U_e\in[0,1]\), independently of the priorities. For every \(f\) choosing \(e\), the paths through \(x\) and \(y\) prescribe opposite directions for \(f\). Use the direction through \(x\) if \(U_e\) is at most the prescribed marginal probability of that direction; otherwise use the direction through \(y\). Orient pairs of degree zero independently with marginals (2).

First count triples with **two original arcs**. If these form a directed two-edge path, their triple score is \(1\) when its missing endpoint pair is oriented along the path, and \(-2\) otherwise. Thus the expected sum over all such paths with endpoint pair \(f\) is
\[
s_f-3\bigl(k_f(1-p_f(v))+\ell_f p_f(v)\bigr)
=-\frac{2d_f}{s_f}. \tag{3}
\]
Take this as zero when \(s_f=0\). Two original arcs forming an in-star or out-star have score zero. Triples with three original arcs are transitive and also have score zero.

It remains to pay for (3) using triples with at least two missing pairs.

### 3. The overlap paid by one triple

For distinct missing pairs \(f,g\) sharing an endpoint, write
\[
I_{fg}=|N_H(f)\cap N_H(g)|,\qquad
h_{fg}=\frac{I_{fg}}{\sqrt{d_fd_g}},
\]
with \(h_{fg}=0\) if either degree vanishes. We prove that **each triple with at least two missing pairs has expected score at least the sum of \(h_{fg}\) over its pairs of missing pairs**.

**One original arc.** Let \(v\) be the common endpoint of the two missing pairs \(f,g\), and view both from \(v\). If \(h_{fg}=0\), the claim is immediate: the possible triple scores are \(0,\tfrac12,1\). Suppose \(h=h_{fg}>0\). The probability that \(f,g\) choose the same representative is
\[
J=\frac{I_{fg}}{d_f+d_g-I_{fg}}\ge h^2. \tag{4}
\]
The formula follows by taking the first element of the union of the two neighborhoods. The inequality is equivalent to \((d_f-I_{fg})(d_g-I_{fg})\ge0\).

Write \(\delta=\delta_f(v)\), \(\delta'=\delta_g(v)\). Conditional on a common representative, its distinguished endpoint prescribes the **same sense at \(v\)** for both pairs: either both directions point out of \(v\), or both point into \(v\). Their shared uniform threshold therefore makes their senses differ with probability \(|\delta-\delta'|/2\). For distinct representatives the thresholds are independent. Hence
\[
P_{\rm opp}:=\Pr(\text{opposite senses at }v)
=J\frac{|\delta-\delta'|}{2}
 +(1-J)\frac{1-\delta\delta'}2. \tag{5}
\]

We also need
\[
|\delta-\delta'|\le \frac23\frac{1-h}{1+h}. \tag{6}
\]
To see this, abbreviate the path counts by \(k,\ell,k',\ell'\), and assume \(k\ell'\ge k'\ell\). Each common representative has one endpoint in \(K_f\cap K_g\) and one in \(L_f\cap L_g\), so \(I_{fg}\le k'\ell\). Thus \(h\le t:=\sqrt{k'\ell/(k\ell')}\). By AM–GM,
\[
\frac{k}{k+\ell}-\frac{k'}{k'+\ell'}
=\frac{k\ell'-k'\ell}{(k+\ell)(k'+\ell')}
\le\frac{\sqrt{k\ell'}-\sqrt{k'\ell}}
         {\sqrt{k\ell'}+\sqrt{k'\ell}}
=\frac{1-t}{1+t}.
\]
Equation (2) gives (6).

When the senses at \(v\) coincide, the score is \(1\). In the two opposite-sense configurations it is \(0\) or \(\tfrac12\); their probabilities differ in absolute value by \(|\delta-\delta'|/2\). The expected loss from score \(1\) is therefore at most
\[
\begin{aligned}
\tfrac34P_{\rm opp}+\tfrac18|\delta-\delta'|
&=\tfrac38(1-J)(1-\delta\delta')
  +\left(\tfrac38J+\tfrac18\right)|\delta-\delta'|\\
&\le \tfrac5{12}(1-h^2)+\tfrac13\frac{1-h}{1+h}\\
&\le 1-h .
\end{aligned}
\]
Here we used (4), (6), and \(|\delta|,|\delta'|\le1/3\). The last inequality follows from \(5x/12+1/(3x)\le1\) for \(1\le x\le2\), with \(x=1+h\). This proves the required score of at least \(h\).

**No original arcs.** Label the vertices \(1,2,3\), and write \(f_{ij}=\{i,j\}\). For \(\{i,j,k\}=\{1,2,3\}\), let \(a_i\) count vertices \(x\) with \(i\to x,\ x\to j,\ x\to k\), and let \(b_i\) count the reversed configuration. Put \(z_i=\sqrt{a_i b_i}\). By (1),
\[
I_{f_{ij},f_{ik}}=a_i b_i.
\]
Also, the paths from \(i\) to \(j\) include the disjoint sets of intermediates counted by \(a_i\) and \(b_j\), and likewise in reverse. Hence
\[
d_{f_{ij}}\ge(a_i+b_j)(a_j+b_i)\ge(z_i+z_j)^2.
\]
It follows that the three overlap charges sum to at most
\[
\sum_{i=1}^3\frac{z_i^2}{(z_i+z_j)(z_i+z_k)}\le1.
\]
Indeed, on taking a common denominator the numerator is the denominator minus \(2z_1z_2z_3\). If two \(z_i\)'s vanish there is at most one nonzero charge, itself at most \(1\). An all-missing triple always has score at least \(1\), proving the claim.

### 4. Summing the charges

Let \(F_+=\{f:d_f>0\}\), put \(w_f=1/\sqrt{d_f}\) on \(F_+\) and zero elsewhere, and let
\[
Q=\sum_{\substack{\{f,g\}\subseteq F\\ |f\cap g|=1}}h_{fg}.
\]
The key aggregate inequality is
\[
Q+|F_+|\ \ge\ \sum_{e\in F_+}\sqrt{d_e}. \tag{7}
\]

To prove it, expand \(I_{fg}\) over common neighbors \(e\). For a fixed \(e\in F_+\), its neighbors are the cells of the \(k_e\times\ell_e\) grid in (1). Two distinct cells share an original vertex precisely when they share a row or a column. Set \(t_e=\sum_{f\sim_H e}w_f\). The sum of \(w_fw_g\) over these unordered pairs of cells is at least
\[
\frac12\left(\frac1{k_e}+\frac1{\ell_e}\right)t_e^2
-\sum_{f\sim_H e}w_f^2.
\]
This is Cauchy–Schwarz on the row sums and column sums separately, after subtracting the diagonal terms. Summing over \(e\), the subtracted terms total \(|F_+|\). Moreover,
\[
\frac12\left(\frac1{k_e}+\frac1{\ell_e}\right)\ge\frac1{\sqrt{d_e}},
\qquad
\sum_e t_e=\sum_f d_fw_f=\sum_f\sqrt{d_f}.
\]
A final Cauchy–Schwarz gives
\[
Q+|F_+|\ge\sum_{e\in F_+}\frac{t_e^2}{\sqrt{d_e}}
\ge\frac{(\sum_e t_e)^2}{\sum_e\sqrt{d_e}}
=\sum_e\sqrt{d_e},
\]
with (7) immediate if \(F_+\) is empty.

Now \(2d_e/s_e\le\sqrt{d_e}\) by AM–GM. Combining the incident-pair contribution, (3), the triple bounds, and (7), we get
\[
\mathbb E Z(T)
\ge 2|F|-\sum_{e:s_e>0}\frac{2d_e}{s_e}+Q
\ge 2|F|-|F_+|
\ge |F|.
\]
For nonempty \(G\), some completion and pivot therefore satisfy \(m_v\ge\tfrac32 b_v\), strictly if \(F\ne\varnothing\). Induction on \(|V(G)|\) now gives
\[
\beta(G)
\le b_v+\beta(G[L_v])+\beta(G[R_v])
\le b_v+\tfrac23\bigl(\gamma(G)-m_v\bigr)
\le\tfrac23\gamma(G).
\]
The empty graph is the base case. This proves the theorem.

### Why this stops at \(2/3\)

There is a sharp obstruction to improving the **uniform sum over pivots** used here. Take the CSS example consisting of four transitive tournaments of size \(t\) around a directed 4-cycle, with all arcs from each block to the next and opposite blocks nonadjacent. ([arxiv.org](https://arxiv.org/pdf/math/0702147))

Replace \(\tfrac32\) in \(Z(T)\) by \(p\in(3/2,2]\). Each of the \(2t^2\) missing pairs has exactly \(t\) two-edge paths in each direction. Whatever its orientation, its path triples contribute \(2t(1-p)\). There are \(4t\binom t2\) one-original-arc triples, each scoring at most \(1\), and no all-missing triples. Thus **every** completion satisfies
\[
\sum_v(m_v-pb_v)
\le 4t^2+4(1-p)t^3+4t\binom t2
=(6-4p)t^3+2t^2<0
\]
for sufficiently large \(t\). So the remaining gap to \(1/2\) cannot be closed just by finding a better distribution on completions for this same averaged inequality. It would require, for example, selecting pivots nonuniformly or exploiting slack inside the recursive subproblems.