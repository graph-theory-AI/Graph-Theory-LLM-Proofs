```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "The general conjecture remains open, but five is the exact orientable cover number for both 52-vertex Petersen-coloring counterexamples of Goedgebeur et al. and for their infinite family at every even order at least 60.",
  "would_publish": true,
  "caveats": "This proves a result for a specific family, not for all snarks of those orders; the local reduction does not handle graphs without the Petersen four-pole.",
  "status_check": "open",
  "status_sources": [
    "Sang-il Oum, A proof of the cycle double cover conjecture by OpenAI: An exposition, arXiv:2607.16356v3",
    "Radek Hušek and Robert Šámal, Exponentially Many Circuit Double Covers, arXiv:2607.24724",
    "Gunnar Brinkmann, Jan Goedgebeur, Jonas Hägglund and Klas Markström, Generation and properties of snarks, DOI:10.1016/j.jctb.2013.05.001",
    "Davide Mattiolo, Giuseppe Mazzuoccolo, Jozef Rajník and Gloria Tabarelli, Geometric description of d-dimensional flows of a graph, arXiv:2510.19411",
    "Jan Goedgebeur, Jorik Jooken, Edita Máčajová, Davide Mattiolo, Giuseppe Mazzuoccolo and Nikolay Ulyanov, Disproving the Petersen Coloring Conjecture: Theoretical Analysis and an Infinite Family of Counterexamples, arXiv:2608.10028v4",
    "Nikolay Ulyanov, Graph Puzzles III.2-preview: Strong five-cycle double covers, DOI:10.5281/zenodo.23189149",
    "Felipe Santibáñez-Leal, Exact Invariants of Five Counterexamples to the Petersen Coloring Conjecture: Covers, Flows, Defect Two and Unbounded Abnormal Edges, DOI:10.5281/zenodo.24239715"
  ],
  "new_relative_to": "Goedgebeur et al. checked ordinary five-covers on five individual Petersen-coloring counterexamples; Santibáñez-Leal reports ordinary five-covers and separate nowhere-zero 5-flows. Here the orientations are compatible, and the proof covers the infinite family in Theorem 8 of arXiv:2608.10028v4 by classifying the boundary flows of its Petersen four-pole."
}
```

## Phase 1 — Status as of November 30, 2026

I found no proof or disproof of the general orientable conjecture. The distinction in the September review survives checking the sources: the OpenAI paper proves the ordinary CDC theorem; Oum’s **Theorem 18** gives eight even subgraphs, while **Conjecture 21** is precisely the orientable five-cover problem. Hušek and Šámal, who cite Oum and disclose model assistance, give a flow criterion for an **unoriented** five-cover in §3.4. The older direct computational result for the oriented problem is Brinkmann et al., Observation 6.3: it holds for all snarks on at most 36 vertices. ([cdn.openai.com](https://cdn.openai.com/pdf/04d1d1e4-bc75-476a-97cf-49055cd98d31/cdc_proof.pdf))

I searched both *oriented* and *orientable*, with “5-cycle double cover,” “five cycle double cover,” “5-OCDC,” “Petersen four-pole,” and “5-flow”; checked papers citing the CDC proof; and checked the OpenAI manuscript index and update history. The October 6 Ulyanov preprint concerns retaining a prescribed circuit in a five-cover, not orienting that cover. ([github.com](https://github.com/openai/math/blob/main/history.md?ref=anyfeeds))

The most useful development for an attack is the September 30 revision of **Goedgebeur et al.** It constructs two 52-vertex counterexamples to Petersen coloring and a family of cyclically 4-edge-connected counterexamples of girth five at every even order \(n\ge60\). Its final paragraph reports ordinary five-covers for five individual graphs. The November 15 preprint of **Santibáñez-Leal** reports both ordinary five-covers and nowhere-zero 5-flows on those five graphs, as separate certificates. Neither result supplies the compatible orientations needed here. ([arxiv.org](https://arxiv.org/abs/2608.10028v4))

## Phase 2 — An orientable five-cover for the Petersen-coloring counterexample family

**Theorem.** Both 52-vertex graphs of Goedgebeur et al., and the graphs constructed in the proof of their Theorem 8, admit orientable double covers by five even subgraphs. Five is best possible on every one of these graphs.

The key is a local result independent of this family: the Petersen four-pole admits **all but two types** of balanced boundary assignment for an orientable five-cover. In particular, it is a reducible configuration for the conjecture.

### 1. The boundary assignments of the Petersen four-pole

Write \(ij=e_i-e_j\), where \(e_1,\ldots,e_5\) are the standard basis vectors, and put \(R=\{ij:i\ne j\}\). On arbitrarily oriented edges, an \(R\)-valued flow is exactly an orientable five-cover: its five coordinates are signed circulations, and each edge has one positive and one negative coordinate. Conversely, orienting the five even subgraphs gives such a flow. This is the \(d=5\) case of Mattiolo et al., Theorem 2.2. In particular we must conserve the vectors **over the integers**, not modulo two. ([ajc.maths.uq.edu.au](https://ajc.maths.uq.edu.au/pdf/94/ajc_v94_p376.pdf))

Let \(W\) be the Petersen graph with two adjacent vertices removed, retaining the four dangling edges as ports. Its rim is an 8-cycle. The four port vertices alternate with four other vertices, and opposite vertices among those other four are joined by chords. Number the ports \(0,1,2,3\) in rim order. This is the four-pole \(W\) of Goedgebeur et al. ([arxiv.org](https://arxiv.org/pdf/2608.10028))

**Boundary lemma.** Let \(b_i\in R\) be measured *outward* at port \(i\), with \(\sum_i b_i=0\). Then \(b\) extends to an \(R\)-flow on \(W\), except in the following cases, up to dihedral symmetry of the ports:
\[
 (a,-a,a,-a),\qquad
 (a,-c,c,-a)\quad\text{with }\operatorname{supp}(a)\cap\operatorname{supp}(c)=\varnothing.
\]

**Proof.** The endpoints of one chord see port pairs \(03\) and \(12\); those of the other see \(01\) and \(23\). Direct the eight rim edges toward the port vertices. Write \(t_i,s_i\) for the values arriving at port vertex \(i\) from the first and second chord, respectively. The necessary and sufficient conditions are
\[
\begin{split}
 &t_i,s_i\in R,\qquad t_i+s_i=b_i,\\
 &t_0+t_3=-(t_1+t_2)\in R,\qquad
 s_0+s_1=-(s_2+s_3)\in R. \tag{1}
\end{split}
\]
Indeed, the last two sums determine the two chord values.

Here is the full positive certificate table. Only \(t\) needs to be given, since \(s=b-t\).
   
| \(b_0,b_1,b_2,b_3\) | \(t_0,t_1,t_2,t_3\) |
|---|---|
| \(12,12,21,21\) | \(52,15,41,24\) |
| \(12,23,21,32\) | \(14,13,41,31\) |
| \(12,32,23,21\) | \(52,35,43,24\) |
| \(12,23,32,21\) | \(52,25,42,24\) |
| \(12,34,21,43\) | \(13,32,24,41\) |
| \(12,23,34,41\) | \(52,25,54,45\) |
| \(12,23,41,34\) | \(52,25,42,24\) |

For exhaustiveness, regard the four roots as arcs on the five indices. Balance says the arcs form a directed 4-cycle on distinct indices or two directed 2-cycles. For a 4-cycle, its arcs occur around the rim in cycle order or in crossed order, the last two rows. For two 2-cycles:

* With identical supports, the signs are grouped or alternating.
* With supports meeting in one index, the inverse pairs occupy opposite ports or adjacent ports. In the adjacent case there are two types, according as the roots at opposite ports have the same or different sign at the common index. These are precisely the three middle shared-support rows.
* With disjoint supports, the inverse pairs occupy opposite or adjacent ports.

Here one may permute indices, use a symmetry of the square, or negate all values. This leaves just the two stated exceptions.

To prove **nonextension**, write either exception as \(b=(a,-c,c,-a)\), where \(c=a\) or the supports are disjoint. For \(a=ij\), the possible first summands in a decomposition of \(a\) into two roots are
\[
 D(a)=\{ih,hj:h\notin\{i,j\}\}.
\]
By (1), \(x=t_0,x'=-t_3\) belong to \(D(a)\), and \(y=-t_1,y'=t_2\) belong to \(D(c)\), with
\[
 x-x'=y-y'=r\in R.
\]
Two elements of \(D(ij)\) can differ by a root only if both start at \(i\) or both end at \(j\). Thus \(r\) uses two indices outside \(\operatorname{supp}(a)\cup\operatorname{supp}(c)\). This is impossible for disjoint supports. If \(c=a\), write \(r=pq\). Each of \(x,y\) is then either \(iq\) or \(pj\). Their difference is zero or is not a root, whereas (1) requires \(s_0+s_1=y-x\in R\). This proves the lemma. \(\square\)

Two consequences will be useful:

1. **Two pairs can be carried through \(W\)** in any prescribed port order if their values are \(a,-a,c,-c\) and the two supports meet in exactly one index.
2. **Opposite ports can always be joined in pairs:** \((a,c,-a,-c)\) extends for arbitrary roots \(a,c\), even when their supports are disjoint.

There is also an immediate **minimal-counterexample reduction**. Replace an induced copy of \(W\) with four external edges by two adjacent cubic vertices, distributing the ports two to each. Every flow on the replacement lifts: the sum at either pair of ports is a root, namely the signed value on the new central edge. Neither forbidden boundary type has *any* pair whose sum is a root. The distribution can be chosen to preserve bridgelessness: put two attachments of the same exterior component on different new vertices, so the central edge is not a bridge. Such attachments exist since the original graph is bridgeless; all other edges remain nonbridges since the replacement is connected and its contraction gives the same contracted graph as before. Hence a smallest bridgeless cubic multigraph counterexample cannot contain this four-pole.

### 2. The two graphs of order 52

Use the three blocks \(F_i\), indexed cyclically, in Figures 4, 7 and 8 of Goedgebeur et al. Each block has two copies of \(W\), joined by a direct edge \(L\) and also by a two-edge path through a vertex \(z_i\). A spoke joins \(z_i\) to the common central vertex. Each copy of \(W\) has one external red port and one external blue port. The two blue ports of \(F_i\) are joined to the two red ports of \(F_{i+1}\). The proof below works for either pairing at every join. ([arxiv.org](https://arxiv.org/pdf/2608.10028v4))

Orient these inter-block edges forward around the ring. At each join distinguish one of its two edges. Give the distinguished edge leaving \(F_i\) value \(r_i\), and the other edge value \(d\), where initially
\[
 r_1=14,\qquad r_2=24,\qquad r_3=34,\qquad d=54.
\]
Give the spoke directed from \(z_i\) to the center value \(r_{i-1}-r_i\). This is a root, and the three spoke values sum to zero.

It remains to conserve flow inside \(F_i\). Think of the distinguished input as carrying \(r_{i-1}\) until it reaches \(z_i\), where it changes to \(r_i\). The other input carries \(d\) unchanged. The following instructions prescribe values **at the ports**; the boundary lemma supplies the actual interiors.

* If the distinguished input and output are on different copies of \(W\), route the distinguished input through \(z_i\) to its output, and the other input through \(L\) to its output.
* If they are on the same copy \(A\), go from \(A\) through \(z_i\) to the other copy, then back along \(L\) to \(A\) and out. Pair the two \(d\)-ports at the other copy.

Every \(W\) now sees two inverse pairs on distinct supports sharing index \(4\). This includes the second case, where \(A\) sees the two values \(r_{i-1},r_i\). Consequence 1 fills every copy. This proves the result for both 52-vertex graphs.

### 3. Extending to every order in the infinite family

Theorem 8 of Goedgebeur et al. uses four replacements \(W\mapsto M_j\). A single replacement in a 52-vertex graph gives orders \(60,62,64,66\); subsequent replacements by \(M_1\) increase the order by eight. The port order in their Figure 9 is \(1,2,3,4\), with natural pairs \(13,24\), meaning here **port numbers**, not roots. ([arxiv.org](https://arxiv.org/html/2608.10028))

First, \(M_1\) preserves **every** boundary assignment realized by \(W\). It consists of two copies in series. Keep the original flow on the first; use opposite port pairs of the second to continue its two output values. The crossing of the output labels in Figure 9 gives exactly the original port identification. Consequence 2 applies irrespective of the two values. ([arxiv.org](https://arxiv.org/pdf/2608.10028v4))

For the other three starting replacements we need only one boundary assignment each. The following observation lets us obtain it with ordinary three-edge-colorings.

**Paired-port observation.** Suppose a cubic four-pole has a proper three-edge-coloring whose port colors are \(A,B,A,B\), \(A\ne B\). It admits a root flow carrying one value between ports \(1,3\) and another between \(2,4\), with the two supports meeting in exactly one index.

To see this, close the equally colored port pairs to make two edges. For each of the three colors, orient the circuits formed by the *other* two colors. The three corresponding signed circulations give each edge a vector in \(\mathbb R^3\) with two entries \(\pm1\) and zero at its own color. Apply the linear map whose columns are
\[
 \tfrac12(1,1,-1,-1),\quad
 \tfrac12(1,-1,1,-1),\quad
 \tfrac12(1,-1,-1,1).
\]
It takes every such vector to a root on four indices and preserves inner products. The two closing edges, having different colors, had inner product \(\pm1\). Their roots therefore share exactly one index. Reopen the edges. \(\square\)

Here are explicit checks of the required colorings for Figure 9. To read them, one may temporarily replace an intact \(W\) by two wires between opposite ports. Any two wire colors lift: closing the wires gives an 8-cycle with four antipodal chords. Color the rim alternately and all chords with the third color. To make the two closing chords different, interchange the third color and one rim color on one of their alternating squares; the two closing chords belong to different such squares. Permuting colors now gives either prescribed pair. ([arxiv.org](https://arxiv.org/pdf/2608.10028v4))

* **\(M_2\).** Straightening its two copies of \(W\) gives a wire from port 1 to port 3, and two vertices joined by two parallel edges, with ports 2 and 4 at the respective vertices. Give the wire color \(A\), ports 2 and 4 color \(B\), and the parallel edges colors \(A,C\).
* **\(M_3\).** Straighten both copies. The four intervening vertices form an upper pair and a lower pair, each joined horizontally; the other two links match the left vertices to the right vertices. Ports 1 and 3 lead to the upper pair, 2 and 4 to the lower. Give the upper horizontal edge \(B\), the lower one \(A\), and both matching links \(C\).
* **\(M_4\).** Straighten the right-hand \(W\); one wire joins ports 1 and 3. Close ports 2 and 4. For a checkable certificate on the remaining 14 vertices, name them in rows of Figure 9, left to right, from top to bottom:
  \[
  A_1,A_2;\quad B_1,\ldots,B_4;\quad C_1,C_2,C_3;\quad D_1,\ldots,D_5.
  \]
  A Hamiltonian cycle, written cyclically, is
  \[
  D_1,C_1,B_1,B_2,A_1,A_2,B_4,B_3,C_2,D_3,D_4,D_5,C_3,D_2.
  \]
  It misses the closing edge \(B_1D_1\). Color the cycle alternately \(A,C\) and its complementary matching \(B\). Give the separate \(1\)-to-\(3\) wire color \(A\).

Finally, select the copy of \(W\) to be replaced in the 52-vertex construction. Choose the distinguished input to enter its red port and the distinguished output of that block to leave the *other* copy. At the selected copy the prescribed pairs are then red-to-\(z_i\) and \(L\)-to-blue. These are precisely its two opposite port pairs. ([arxiv.org](https://arxiv.org/pdf/2608.10028v4))

Use the flow from the paired-port observation on \(M_j\). Rename its common support index \(4\), and the two noncommon indices to match \(r_{i-1}\) and \(d\). There is no sign obstruction: one may negate **all three** \(r_i\) together and may independently negate \(d\). These choices match both prescribed directions on \(M_j\) without changing any of the support or conservation checks in §2. This proves all four starting orders. The \(M_1\) extension then proves the theorem for the entire stated family.

For sharpness, a three-edge-coloring would give a Petersen coloring by mapping the three colors to a single Petersen vertex-star. Thus none of these graphs is three-edge-colorable. By Jaeger’s four-cover criterion for loopless cubic graphs, none even has an *unoriented* four-cover. The orientable cover number is therefore exactly five. ([arxiv.org](https://arxiv.org/pdf/2608.10028v4))

**Remaining gap.** The boundary lemma rules out a specific configuration in a smallest counterexample; it does not imply that an arbitrary cubic graph contains that configuration or admits a comparable reduction. The general orientable five-cover conjecture is not resolved by this argument.