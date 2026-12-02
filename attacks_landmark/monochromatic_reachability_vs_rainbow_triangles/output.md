```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "In an inclusion-minimal counterexample, no weak component of any color can be an in-star or an out-star; consequently the conjecture holds whenever one color class is a disjoint union of such stars.",
  "would_publish": false,
  "caveats": "The result is for finite nonempty tournaments. Each star must be uniformly oriented, although different stars may have different orientations. The general conjecture remains unresolved.",
  "status_check": "open",
  "status_sources": [
    "B. Sands, N. Sauer, R. Woodrow, On monochromatic paths in edge-coloured digraphs, DOI 10.1016/0095-8956(82)90047-8",
    "H. Galeana-Sánchez, R. Rojas-Monroy, A counterexample to a conjecture on edge-coloured tournaments, DOI 10.1016/j.disc.2003.11.015",
    "H. Galeana-Sánchez, R. Rojas-Monroy, Monochromatic Paths and at Most 2-Coloured Arc Sets in Edge-Coloured Tournaments, DOI 10.1007/s00373-005-0618-z",
    "A. Georgakopoulos, P. Sprüssel, On 3-coloured tournaments, arXiv:0904.1967v2",
    "M. Melcher, K. B. Reid, Monochromatic sinks in nearly transitive arc-colored tournaments, DOI 10.1016/j.disc.2010.04.003"
  ],
  "new_relative_to": "Georgakopoulos–Sprüssel, Theorem 3.1, excludes isolated vertices in every color class of an inclusion-minimal counterexample. The reduction below also excludes every nontrivial weak component that is an in-star or an out-star, improving the resulting per-color edge lower bound from ceil(n/2) to ceil(2n/3)."
}
```

## Phase 1 — Status

**I found no resolution or new advance on the three-color question between May 8 and November 30, 2026.** I searched for the original authors and the Georgakopoulos–Sprüssel paper, followed citing papers, and ran date-restricted arXiv searches using “monochromatic sink,” “monosource,” “kernel by monochromatic paths,” and “rainbow directed triangle.” I also checked the `openai/math` overview. Two recent hits were not advances on this question: the August 17 ProbXiv construction uses **four** colors, and the October 17 Prove2Me entry formalizes the block-coloring theorem from the original 1982 paper. The known four-color example contains a rainbow directed 4-cycle, so it does not refute the separate Open Problem Garden question allowing a rainbow cycle of *any* length. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

The supplied review understates the prior structural result. Galeana-Sánchez and Rojas-Monroy proved the case where every vertex sees at most two colors. Georgakopoulos and Sprüssel proved that in an **inclusion-minimal counterexample every vertex sees all three colors**. Other prior cases include the one-sided palette condition in Galeana-Sánchez–Llano–Montellano-Ballesteros, Corollary 2; the feedback-vertex-number-one case of Melcher–Reid, even with arbitrarily many colors; and the three-switch condition of Aikin–Bland, Theorem 1.3. I did not find the star-component exclusion below in these results. ([academia.edu](https://www.academia.edu/116021290/Monochromatic_Paths_and_at_Most_2_Coloured_Arc_Sets_in_Edge_Coloured_Tournaments))

## Phase 2 — Excluding a monochromatic star component

Call a vertex a **monosource** if it reaches every other vertex by monochromatic paths. Call a tournament **critical** if it has neither a rainbow directed triangle nor a monosource, but every proper nonempty induced subtournament has a monosource. A component of a color means a weak component: directions are ignored when determining its vertex set.

**Theorem.** In a critical three-colored tournament, no component of a color is an out-star or an in-star, including a single edge.

The point is that this excludes even **one** such component, without restricting that color anywhere else in the tournament.

### 1. Putting a hypothetical star on the critical cycle

Write \(x\leadsto_c y\) for reachability in color \(c\). We use three known facts about a critical tournament \(T\):

1. It has a directed Hamilton cycle \(C\) on which the **only** other vertex not monochromatically reachable from \(x\) is its predecessor \(x^-\).
2. Every vertex sees all three colors, and its outgoing arcs use at least two colors.
3. Reversing all arcs preserves criticality.

These are Lemmas 2.1 and 2.3, Proposition 2.4, and Theorem 3.1 of Georgakopoulos–Sprüssel; the Hamilton-cycle lemma is attributed there to Shen. ([arxiv.org](https://arxiv.org/pdf/0904.1967))

By reversal it suffices to exclude a green out-star. Among critical tournaments having such a component, choose \(T\) with the fewest vertices. Let \(W\) be the vertex set of the component and \(u\) its center. We have \(W\ne V(T)\), since otherwise \(u\) beats everyone directly.

Divide \(W\) into its maximal consecutive runs on \(C\). Concatenate the runs in **any** order, preserving the order within each run. If \(a\) precedes \(b\) in the resulting linear order, then \(b\ne a^-\): two vertices of \(W\) consecutive on \(C\) belong to the same run. Thus \(a\) monochromatically reaches \(b\) in \(T\).

Replace the arcs inside \(W\) by the transitive tournament in this linear order. For each new arc \(a\to b\), choose red or blue if \(a\leadsto_{\rm red}b\) or \(a\leadsto_{\rm blue}b\) in \(T\); otherwise choose green. Denote the result by \(T'\). Two properties matter:

- Every monochromatic reachability in \(T'\) already held in \(T\): expand each replacement arc into a path of its assigned color, then erase repetitions. Thus \(T'\) has no monosource.
- Every green arc in the replacement was already present with the same orientation, since the only nontrivial green paths meeting \(W\) are the original star arcs. There is no rainbow directed triangle inside the transitive \(T'[W]\). In a triangle with two vertices in \(W\) and one outside, both crossing arcs are red or blue, so a new rainbow directed triangle would require a changed green arc. Hence \(T'\) has no rainbow directed triangle either.

**No such replacement can lose a green arc.** Indeed, its leaf would then be green-isolated in \(T'\). Take a critical induced subtournament \(S\) of \(T'\). By fact 2, \(S\) omits that leaf, so it is smaller than \(T\). It must contain at least two vertices of \(W\), since otherwise it is an unchanged proper induced subtournament of \(T\). Again by fact 2, each vertex of \(S\cap W\) has a green neighbor in \(S\). Therefore \(S\cap W\) consists of \(u\) and a nonempty set of surviving green leaves, and is a green out-star component of \(S\). This contradicts the choice of \(T\).

It follows that \(W\) is one consecutive run starting at \(u\). Otherwise we could put a leaf before \(u\), losing its green arc. Also, \(u\) cannot reach any leaf in red or blue, since the replacement would use that color instead of green.

### 2. A two-color recurrence outside the star

Write the cycle as
\[
C=(u,v,x_1,\ldots,x_m,u),\qquad
W=\{u,v,x_1,\ldots,x_k\},\qquad 0\le k<m,
\]
so \(v\) is the first leaf. In particular,
\[
u\not\leadsto_{\rm red}v,\qquad u\not\leadsto_{\rm blue}v. \tag{1}
\]

For every \(i\), \(v\) reaches \(x_i\), and \(x_i\) reaches \(u\). Neither reachability can be green: \(v\) has no outgoing green arc and \(u\) has no incoming green arc. The two reachabilities cannot share a color, since \(v\) does not reach its predecessor \(u\). Thus there is a unique \(q_i\in\{\mathrm{red},\mathrm{blue}\}\) such that
\[
v\leadsto_{q_i}x_i,\qquad x_i\leadsto_{\bar q_i}u,
\]
where the bar denotes the other color. The sequence \((q_i)\) is not constant, since the outgoing arcs of \(v\) use at least two colors.

For \(i>k\), the vertex \(x_i\) lies outside the green component of \(u,v\). The following reachabilities, when their indices are in range, are therefore red or blue, and their colors are forced:
\[
\begin{aligned}
u&\leadsto_{q_{i+1}}x_i &&(k<i<m),\\
x_i&\leadsto_{\bar q_{i-1}}v &&(k<i\le m,\ i\ge2).
\end{aligned} \tag{2}
\]
Indeed, in the first line the other color would let \(x_{i+1}\) reach its predecessor \(x_i\) through \(u\). In the second line the other color would let \(x_i\) reach its predecessor \(x_{i-1}\) through \(v\). Existence in each line follows from fact 1. By (1), the two colors in (2) must differ whenever both lines apply. Consequently
\[
q_{i+1}=q_{i-1}\qquad (i>k,\ 2\le i<m). \tag{3}
\]

### 3. Ruling out both sizes of star

**At least two leaves (\(k\ge1\)).** The segment
\[
v,x_1,\ldots,x_k,x_{k+1}
\]
has no green arc. In fact it is monochromatic. To see this, suppose that consecutive arcs \(a\to b\to d\) of the segment have different colors. By fact 1, \(d\) reaches \(a\). It cannot do so in the color of \(a\to b\), since then \(d\) reaches \(b\); nor in the color of \(b\to d\), since then \(b\) reaches \(a\). So \(d\) must reach \(a\) in green. But \(a\) is a leaf, and \(d\) is either another leaf with no outgoing green arc or a vertex outside \(W\). Both are impossible.

We now have \(q_1=\cdots=q_{k+1}\). Since these include two consecutive equal labels, (3) propagates the equality through \(q_m\), contradicting nonconstancy.

**A single edge (\(k=0\)).** Now (3) makes the whole sequence two-periodic, so nonconstancy means it alternates. For each \(i<m\), the cycle arc \(x_i\to x_{i+1}\) must be green. If it had color \(q_i\), then
\[
v\leadsto_{q_i}x_i\to_{q_i}x_{i+1}\leadsto_{q_i}u.
\]
If it had color \(q_{i+1}\), then (2) would instead give
\[
u\leadsto_{q_{i+1}}x_i\to_{q_{i+1}}x_{i+1}\leadsto_{q_{i+1}}v,
\]
contrary to (1).

The arc between \(v\) and \(x_i\) has color \(q_i\) **in either orientation**: for an arc out of \(v\) this is the definition, and for an arc into \(v\) it follows from (2) and \(\bar q_{i-1}=q_i\). Therefore \(v\to x_i\) and \(x_{i+1}\to v\) cannot both hold, since together with the green arc \(x_i\to x_{i+1}\) they would form a rainbow directed triangle. Starting from \(v\to x_1\), we obtain \(v\to x_m\). But then
\[
u\ \xrightarrow{\rm green}\ v\
  \xrightarrow{q_m}\ x_m\
  \xrightarrow{\bar q_m}\ u
\]
is itself a rainbow directed triangle. This finishes the proof. \(\square\)

### Consequences and remaining gap

If one color class is a disjoint union of in-stars, out-stars, and isolated vertices, that property persists in every induced subtournament. A counterexample would therefore contain a critical one ruled out by the theorem and fact 2. This proves the conjecture on that class, **including when one color is an arbitrarily large matching**.

Also, in an \(n\)-vertex critical tournament every weak component of every color now has at least three vertices. Each color thus has at least
\[
n-\lfloor n/3\rfloor=\lceil 2n/3\rceil
\]
arcs, by counting a spanning tree in each component.

The restriction to uniformly oriented stars matters to the proof: even in a three-vertex directed path, green reachability includes a pair that is not a green arc. The replacement in step 1 could then introduce a genuinely new green arc, and the argument excluding new rainbow triangles across the component would no longer apply.