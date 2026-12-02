```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I prove in ZFC that, for a fixed ultrafilter U admitting U-indivisible graphs, the graphs minor-incomparable with any prescribed family of at most ℵ₁ such graphs contain an order copy of (P(ω₁), ⊆).",
  "would_publish": true,
  "caveats": "This answers Bowler–Geschke–Pitz Question 3, not the classification of all (ℵ₀,ℵ₁)-graphs; the ZFC statement is conditional on the fixed-ultrafilter class being nonempty.",
  "status_check": "open",
  "status_sources": [
    "Reinhard Diestel and Imre Leader, Normal spanning trees, Aronszajn trees and excluded minors, DOI:10.1112/S0024610700001708, §§8–9",
    "Nathan Bowler, Stefan Geschke and Max Pitz, Minimal obstructions for normal spanning trees, arXiv:1609.01042v2, DOI:10.4064/fm337-10-2017, Theorems 1.1, 5.1, 6.2 and Question 3",
    "Max Pitz, A new obstruction for normal spanning trees, arXiv:2005.04150, DOI:10.1112/blms.12495",
    "Nicola Lorenz and Max Pitz, Obstructions for normally spanned sets of vertices, arXiv:2510.04367",
    "Nathan Bowler and Max Pitz, Thin ends and topological spanning trees, arXiv:2610.40458"
  ],
  "new_relative_to": "Bowler–Geschke–Pitz Theorem 6.2 excludes only one minor direction for a prescribed graph under CH. The result below excludes both directions simultaneously, keeps the ultrafilter fixed, and does not need CH. Diestel–Leader's large antichain in §9 instead varies the ultrafilter."
}
```

## Phase 1 — Status as of November 30, 2026

I found no post–May 8, 2026 classification of these graphs up to minor-equivalence. The **binary-or-indivisible minor question** should be distinguished from that broader problem: Bowler, Geschke and Pitz already gave a counterexample under CH in Theorem 5.1. In the other direction, their Theorem 1.1 says that under \(\mathrm{MA}+\neg\mathrm{CH}\), any fixed binary tree with tops embeds as a subgraph of every \((\aleph_0,\aleph_1)\)-graph. These results concern the bipartite class itself and do not require the incorrect two-obstruction characterization of normal spanning trees identified by Pitz. ([arxiv.org](https://arxiv.org/pdf/1609.01042))

I searched the paper titles and citing literature, and ran date-filtered searches combining “binary type,” “indivisible,” “trees with tops,” “ultrafilter,” and “minor” with the authors’ names. I also checked the `openai/math` manuscript overview and searched for model-credited work. Two nearby results are not resolutions: Lorenz–Pitz characterize normally spanned vertex sets, and the October 2026 Bowler–Pitz paper, which credits Claude, concerns end-faithful and topological spanning trees. ([arxiv.org](https://arxiv.org/abs/2510.04367))

The starting point for the attack is **Question 3 at the end of Bowler–Geschke–Pitz**. For a fixed free ultrafilter \(\mathcal U\) and a prescribed \(\mathcal U\)-indivisible \(G\), their Theorem 6.2 constructs, under CH, a \(\mathcal U\)-indivisible \(H\) with \(G\not\preccurlyeq H\). They ask whether one can also ensure \(H\not\preccurlyeq G\). Diestel–Leader’s antichain does not answer this: its members are distinguished by *different* Rudin–Keisler-incomparable ultrafilters. ([arxiv.org](https://arxiv.org/pdf/1609.01042))

## Phase 2 — Two-sided minor avoidance at a fixed ultrafilter

I use the literature’s convention: the bipartition is \((\omega,B)\), where \(|B|=\aleph_1\) and each \(b\in B\) has infinite neighborhood \(N_b\subseteq\omega\). Unlike the Garden’s degree-only wording, this specifies the part sizes. The examples constructed below can also be made connected with degree \(\aleph_1\) at **every** vertex on the countable side, so they satisfy both specifications. ([math.uni-hamburg.de](https://www.math.uni-hamburg.de/home/diestel/papers/Aronszajn.pdf))

Write \(X\subseteq^*Y\) if \(X\setminus Y\) is finite. For a free ultrafilter \(\mathcal U\) on \(\omega\), let \(\mathcal G_{\mathcal U}\) denote the class of graphs above satisfying
\[
 U\in\mathcal U\quad\Longrightarrow\quad
 N_b\subseteq^*U\quad\text{for all but countably many }b.
 \tag{1}
\]
This is \(\mathcal U\)-indivisibility. In particular, if \(P\notin\mathcal U\), only countably many tops \(b\) meet \(P\) in infinitely many neighbors. The exception bound counts **vertices**, even when neighborhoods are repeated. ([arxiv.org](https://arxiv.org/pdf/1609.01042))

**Theorem.** Suppose \(\mathcal G_{\mathcal U}\ne\varnothing\). Given at most \(\aleph_1\) prescribed members of \(\mathcal G_{\mathcal U}\), there are graphs
\[
 (H_S:S\subseteq\omega_1)
\]
in \(\mathcal G_{\mathcal U}\), each minor-incomparable with every prescribed graph, such that
\[
 H_S\preccurlyeq H_T\quad\Longleftrightarrow\quad S\subseteq T.
 \tag{2}
\]
The minors here are ordinary **unlabelled** graph minors. In particular, the answer to Bowler–Geschke–Pitz Question 3 is **yes**.

### 1. What a minor model must preserve

**Lemma.** Let \(G,H\in\mathcal G_{\mathcal U}\), with top neighborhoods \(N_b\) and \(M_c\), respectively. If \(G\preccurlyeq H\), there is an injection \(h\) from all but countably many tops of \(G\) to tops of \(H\) such that
\[
 N_b\subseteq^* M_{h(b)}
 \tag{3}
\]
throughout its domain.

**Proof.** In a minor model, at most countably many branch sets meet the countable side of \(H\). Every other branch set is a singleton, since the tops of \(H\) form an independent set. Thus, except for countably many \(b\), the branch set of \(b\) is a singleton top \(h(b)\), and \(h\) is injective.

For \(n\in\omega\) on the countable side of \(G\), let \(X_n\) be the intersection of its branch set with the countable side of \(H\). Define \(f:\omega\to\omega\) to equal \(n\) on \(X_n\), extending arbitrarily off their union. The sets \(X_n\) are disjoint. The edges required by the model give
\[
 N_b\subseteq f[M_{h(b)}].
 \tag{4}
\]

The key is that **\(f\) preserves \(\mathcal U\)**. Indeed, if \(U\in\mathcal U\) but \(f^{-1}(U)\notin\mathcal U\), then by (1) and injectivity of \(h\), all but countably many \(M_{h(b)}\) meet \(f^{-1}(U)\) only finitely. By (4), \(N_b\cap U\) is then finite for all but countably many \(b\), contradicting (1) for \(G\).

It follows that \(E=\{n:f(n)=n\}\in\mathcal U\). To see this, Katětov’s three-set theorem partitions the nonfixed points into three sets, none containing both \(x\) and \(f(x)\). If the nonfixed points belonged to \(\mathcal U\), one of these sets \(D\) would belong to \(\mathcal U\), giving the contradiction \(D\cap f^{-1}(D)=\varnothing\) with both sets in \(\mathcal U\). ([dml.cz](https://dml.cz/bitstream/handle/10338.dmlcz/105124/CommentatMathUnivCarol_008-1967-3_6.pdf))

Now \(M_{h(b)}\subseteq^* E\) for all but countably many \(b\). For those \(b\), applying \(f\) adds only finitely many points to \(M_{h(b)}\). Equation (4) proves (3). \(\square\)

### 2. Constructing neighborhoods that forbid both directions

List the prescribed graphs as \((G_i:i<\omega_1)\), repeating graphs if necessary; if the list is empty, prescribe any one graph. Write \(N^i_\beta\) for their top neighborhoods, \(\beta<\omega_1\).

We will produce infinite sets \(M_\alpha\notin\mathcal U\), indexed by a closed unbounded set \(C\subseteq\omega_1\), satisfying (1). For each \(i\) there will be a countable exceptional set \(E_i\subseteq\omega_1\). Our two requirements, for \(\alpha\in C\) and \(i<\alpha\), are
\[
\begin{aligned}
 \beta\le\alpha
   &\ \Longrightarrow\ N^i_\beta\not\subseteq^*M_\alpha, \tag{5}\\
 \beta\ge\alpha,\ \beta\notin E_i
   &\ \Longrightarrow\ M_\alpha\not\subseteq^*N^i_\beta. \tag{6}
\end{aligned}
\]

Here is why these suffice. For any partial injection \(h:\omega_1\to\omega_1\), there is a club of \(\gamma\) such that \(h(\gamma)\ge\gamma\) whenever \(h(\gamma)\) is defined: take ordinals closed under the partial inverse of \(h\). We use the elementary fact that closure points of countably many finitary functions on \(\omega_1\) form a club; unboundedness follows by iterating closure countably often, and closedness follows by taking increasing limits.

Let \(J\subseteq C\) contain a club, and use the \(M_\alpha\), \(\alpha\in J\), as top neighborhoods of a graph \(H\). If \(G_i\preccurlyeq H\), the lemma gives some \(\beta>i\) with \(h(\beta)\ge\beta\) and \(N^i_\beta\subseteq^*M_{h(\beta)}\), contradicting (5). If \(H\preccurlyeq G_i\), discard the countably many tops mapped into \(E_i\). Since \(J\) contains a club, there is still an \(\alpha>i\) in the domain with \(h(\alpha)\ge\alpha\), contradicting (6).

We use the following countable selection observation. Suppose \(L_0\supseteq L_1\supseteq\cdots\) are infinite sets, \(\mathcal P\) is a nonempty countable family each of whose members meets every \(L_n\) infinitely, and \(\mathcal Q\) is a countable family of infinite sets. One can choose an infinite \(M\notin\mathcal U\) such that
\[
 M\subseteq^*L_n\ \ (\forall n),\qquad
 |M\cap P|=\aleph_0\ \ (\forall P\in\mathcal P),\qquad
 |Q\setminus M|=\aleph_0\ \ (\forall Q\in\mathcal Q).
 \tag{7}
\]
Indeed, schedule each requirement infinitely often. At step \(n\), choose two fresh points in the scheduled \(P\cap L_n\), one for each of two disjoint candidate sets, and reserve a fresh point of the scheduled \(Q\) for neither. Never reuse a point. Both candidates work, and at most one belongs to \(\mathcal U\).

In both cases below we use
\[
 \mathcal Q_\alpha=\{N^i_\beta:i<\alpha,\ \beta\le\alpha\}
\]
in (7). This is countable and enforces (5). The work is to enforce (6), which potentially has uncountably many requirements at one step.

**Case A: \(\mathcal U\) has a base modulo finite sets of size at most \(\aleph_1\).** Write it as \((U_\xi:\xi<\omega_1)\), so every \(U\in\mathcal U\) almost contains some \(U_\xi\in\mathcal U\). This case alone covers CH. Put \(V_s=\bigcap_{\xi\in s}U_\xi\) for finite \(s\), with \(V_\varnothing=\omega\).

For fixed \(i,s\), only countably many \(\beta\) satisfy \(V_s\subseteq^*N^i_\beta\): choose an infinite \(P\subseteq V_s\) outside \(\mathcal U\) and apply (1) to \(\omega\setminus P\). Taking closure points of bounds for these countable sets yields a club \(C\) of infinite limit ordinals \(\alpha\) such that
\[
 i<\alpha,\quad s\in[\alpha]^{<\omega},\quad \beta\ge\alpha
 \quad\Longrightarrow\quad |V_s\setminus N^i_\beta|=\aleph_0.
 \tag{8}
\]

Fix \(\alpha\in C\). Enumerate the \(U_\xi\) for \(\xi<\alpha\), and take their successive finite intersections as \(L_n\). Choose an infinite \(P_\alpha\notin\mathcal U\) almost contained in every \(L_n\): choose fresh points successively in the \(L_n\), then take an infinite half of the resulting set outside \(\mathcal U\).

This one set deals with all but countably many of the upper-containment requirements. Indeed,
\[
 \mathcal D_\alpha=
 \{N^i_\beta:i<\alpha,\ \beta\ge\alpha,\
                   |P_\alpha\cap N^i_\beta|=\aleph_0\}
\]
is countable by (1). Apply (7) with
\[
 \mathcal P=\{P_\alpha\}\ \cup\
             \{\omega\setminus D:D\in\mathcal D_\alpha\}.
\]
Its hypotheses hold by (8). The resulting \(M_\alpha\) escapes every \(N^i_\beta\) with \(i<\alpha\le\beta\): either \(N^i_\beta\) meets \(P_\alpha\) finitely, or its complement was explicitly scheduled. This proves (6) with \(E_i=\varnothing\). Finally \(M_\alpha\subseteq^* U_\xi\) for every \(\xi<\alpha\), so the resulting family satisfies (1).

**Case B: there is no such base.** For each \(i\), the set
\[
 E_i=\{\beta:N^i_\beta\in\mathcal U\}
\]
is countable. Otherwise these neighborhoods themselves would form a base modulo finite sets: by (1), every \(U\in\mathcal U\) almost contains all but countably many of them.

Take \(C\) to be the club of infinite limit ordinals. For \(\alpha\in C\), choose an infinite \(P_\alpha\subseteq N^0_\alpha\) outside \(\mathcal U\). Collect all the sets \(N^i_\beta\notin\mathcal U\), \(i<\alpha\), that meet \(P_\alpha\) infinitely. This collection is countable by (1). Applying (1) in \(G_0\) to the complement of each collected set, choose \(\delta(\alpha)\ge\alpha\) such that
\[
 R_\alpha=N^0_{\delta(\alpha)}
\]
meets every collected set only finitely.

Apply (7) with \(L_n=P_\alpha\cup R_\alpha\) for every \(n\) and \(\mathcal P=\{P_\alpha,R_\alpha\}\). Each \(N^i_\beta\) with \(i<\alpha\) and \(\beta\notin E_i\) meets at least one of \(P_\alpha,R_\alpha\) only finitely, whereas \(M_\alpha\) meets both infinitely. This proves (6). For concentration, note that
\[
 M_\alpha\subseteq^*N^0_\alpha\cup N^0_{\delta(\alpha)}.
\]
For any \(U\in\mathcal U\), the exceptional indices of \(G_0\) in (1) are bounded in \(\omega_1\). Since \(\delta(\alpha)\ge\alpha\), both sets on the right are almost contained in \(U\) for all sufficiently large \(\alpha\). This proves (1) and completes the construction in ZFC.

### 3. Reading off the minor order

Pass to a subclub \(C'\subseteq C\) on which the \(M_\alpha\) are pairwise almost disjoint. Indeed, for each \(\alpha\), since \(M_\alpha\notin\mathcal U\), condition (1) says that only countably many \(M_\beta\) meet \(M_\alpha\) infinitely. Take closure points of the function bounding those exceptional indices.

Choose a subclub \(C_*\subset C'\) leaving \(\aleph_1\) points outside it; for example, use the limit-indexed points of the increasing enumeration of \(C'\). Partition \(C'\setminus C_*\) into sets \(D_\xi\), \(\xi<\omega_1\), each of cardinality \(\aleph_1\). For \(S\subseteq\omega_1\), take as the tops of \(H_S\) the index set
\[
 J_S=C_*\cup\bigcup_{\xi\in S}D_\xi.
\]
Every \(J_S\) contains a club, so (5)–(6) give the claimed incomparability with all prescribed graphs.

If \(S\subseteq T\), then \(H_S\) is an induced subgraph of \(H_T\). Conversely, a minor model \(H_S\preccurlyeq H_T\) must, by (3), match all but countably many \(\alpha\in J_S\) to \(\beta\in J_T\) with \(M_\alpha\subseteq^*M_\beta\). Almost disjointness forces **\(\beta=\alpha\)**. Thus \(J_S\setminus J_T\) is countable, which is impossible if it contains even one block \(D_\xi\). This proves (2).

For the promised degree condition, add \(0\) to every top neighborhood. Also partition \(C_*\) into countably many uncountable sets, and add \(n\) to every neighborhood indexed by the \(n\)-th set. These finite changes preserve (1), (5), (6), and pairwise almost disjointness. Every \(H_S\) is now connected and every \(n\in\omega\) has degree \(\aleph_1\). \(\square\)

Thus even after fixing the ultrafilter and excluding comparability with \(\aleph_1\) specified graphs, there are \(2^{\aleph_1}\) pairwise minor-incomparable examples: in (2), take the graphs of the functions \(\omega_1\to\{0,1\}\) as pairwise incomparable subsets of \(\omega_1\times\{0,1\}\cong\omega_1\). What remains open is the general classification: (3) is a necessary condition at a fixed ultrafilter, not a claimed criterion for arbitrary minors, and the construction does not classify the divisible graphs.