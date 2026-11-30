```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "For a finite simple digraph with independence number a and induced matching number h, I prove that arc-connectivity at least 3 + min(12a, 36h) suffices for every prescribed out-root to have a nonseparating out-branching.",
  "would_publish": true,
  "caveats": "The bounds are sufficient, not claimed sharp. Neither parameter is bounded on all digraphs, so the universal-k conjecture remains open.",
  "status_check": "open",
  "status_sources": [
    "Hangning Liu, Jørgen Bang-Jensen, Jin Yan, Jia Zhou, Complexity of Arc-Decompositions involving Perfect Matchings and Cycle Factors, arXiv:2608.24031v1 and v2",
    "Jørgen Bang-Jensen, Stéphane Bessy, Frédéric Havet, Anders Yeo, Arc-disjoint in- and out-branchings in digraphs of independence number at most 2, arXiv:2003.02107",
    "Jørgen Bang-Jensen, Stéphane Bessy, Anders Yeo, Non-separating spanning trees and out-branchings in digraphs of independence number 2, arXiv:2007.02834",
    "Ran Gu, Gregory Gutin, Shasha Li, Yongtang Shi, Zhenyu Taoqiu, The smallest number of vertices in a 2-arc-strong digraph which has no good pair, arXiv:2012.03742",
    "Jiangdong Ai, Yiming Hao, Zhaoxiang Li, Qi Shao, Arc-disjoint in- and out-branchings in semicomplete split digraphs, arXiv:2410.12575",
    "SangHyun Park, Arc-disjoint Hamiltonian paths in Cayley digraphs with a normal difference subgroup, arXiv:2610.03763"
  ],
  "new_relative_to": "Bang-Jensen–Bessy–Havet–Yeo guarantee some pair for independence number two, and Bang-Jensen–Bessy–Yeo guarantee a nonseparating out-branching under additional degree hypotheses without prescribing its root. The result here prescribes the root, applies to every bounded independence number and even bounded induced matching number, and gives a case at arc-connectivity three."
}
```

## Phase 1 — Status

**I found no resolution of the universal-\(k\) conjecture as of November 30, 2026.** A post-review source is Liu–Bang-Jensen–Yan–Zhou, arXiv:2608.24031**v1**, August 25, 2026, p. 2: it explicitly identifies the universal-connectivity question with unspecified roots as open. That version is equivalent to the prescribed-root conjecture **over the class of all digraphs**, by Proposition 3 of arXiv:2003.02107. I also checked Liu et al.’s October 27 revision: its new connectivity result concerns deleting two vertex-disjoint cycles, not packing spanning branchings. ([arxiv.org](https://arxiv.org/pdf/2608.24031v1))

The distinction about roots matters **within a restricted class**. Bang-Jensen–Bessy–Havet–Yeo give an independence-number-two counterexample for prescribed roots at connectivity two; their arXiv Conjecture 30 asks whether connectivity **three** suffices for that class. Likewise, the nine-vertex theorem of Gu et al. concerns unspecified roots. One positive prescribed-root result missing from the supplied review is Ai–Hao–Li–Shao, Theorem 1.7: connectivity two suffices for semicomplete split digraphs. It predates the review. ([arxiv.org](https://arxiv.org/pdf/2003.02107))

I searched recent arXiv papers and papers citing the branching and split-digraph results using “good \((u,v)\)-pair,” “non-separating out-branching,” “strong arc decomposition,” and the titles of the key papers. I also searched the `openai/math` manuscript index for “Thomassen,” “branchings,” and “arc-disjoint,” without a match. A relevant AI-assisted result outside that index is Park’s arXiv:2610.03763, Theorem 1.1: it gives two arc-disjoint Hamiltonian paths in a class of two-generator Cayley digraphs. The endpoints are not independently prescribed, so that theorem does not settle the question here. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/CONTENTS.md))

## Phase 2 — A prescribed-root bound

Let \(D\) be a finite loopless digraph without parallel arcs; opposite arcs are allowed. Write \(k=\lambda(D)\), and let \(a\) and \(h\) be the independence number and induced matching number of its underlying simple graph. An out-branching is **nonseparating** if deleting its arcs leaves a strongly connected spanning digraph.

**Theorem.** Every specified vertex \(u\) is the root of a nonseparating out-branching if
\[
\boxed{\quad k\ \ge\ 3+\min\{12a,36h\}.\quad}
\]
The same conclusion holds if \(a\le 2\), \(k\ge 3\), and \(\delta^+(D)\ge44\).

In each case the remaining digraph contains an in-branching rooted at **any** specified \(v\), including \(v=u\). The induced-matching bound covers classes of unbounded independence number: for example, \(k=39\) suffices whenever the underlying graph has no induced \(2K_2\).

### 1. How to use a reserve of arcs

Suppose \(R\) is a spanning \(b\)-arc-strong subdigraph. Write \(D-R\) for deletion of its **arcs**, retaining all vertices. The key observation is
\[
\#\{\text{sink strong components of }D-R\}<b
\quad\Longrightarrow\quad
\text{every }u\text{ roots a nonseparating out-branching of }D. \tag{1}
\]

Indeed, take a representative \(z_i\) from each of the \(t<b\) sink components. In \(R\), pack arc-disjoint out-branchings with root list
\[
u,z_1,\ldots,z_t.
\]
Edmonds’ theorem allows this list, including repetitions: add a super-root with one arc to each listed root and apply the common-root theorem. Every proper nonempty subset of the old vertices has at least \(b\) entering arcs, and the set of all old vertices receives all \(t+1\) new arcs. Each packed tree must therefore use exactly one new arc. ([arxiv.org](https://arxiv.org/pdf/2608.24031v1))

Keep the tree rooted at \(u\). After its deletion, any vertex \(x\) can still reach some \(z_i\) in \(D-R\), and from \(z_i\) it can reach **every** vertex along the packed tree rooted there. This proves (1). The point is that the roots \(z_i\) need not be known when \(R\) is chosen.

### 2. A sparse reserve that leaves large sink components

For \(1\le b\le k\), there is a \(b\)-arc-strong reserve \(R\) covered by \(2b\) underlying trees such that
\[
\delta^+(D-R)\ \ge\ k-2b-4. \tag{2}
\]

To see this, fix \(r\). Apply the LP rounding theorem of Bansal, Khandekar and Nagarajan, *Additive guarantees for degree-bounded directed network design*, Theorem 3.1 at \(\epsilon=0\). Require \(b\) arcs entering every nonempty set not containing \(r\), an intersecting-supermodular requirement on that family. The fractional assignment \(x_e=b/k\) is feasible, with out-degree bounds \(B_w=\lceil b\,d_D^+(w)/k\rceil\). The rounding gives a subdigraph meeting the cut requirements with out-degrees at most \(B_w+4\). Here it is LP feasibility that is needed, as seen directly in their LP (3.1) and rounding algorithm. ([pure.tue.nl](https://pure.tue.nl/ws/files/2938225/Metis244842.pdf))

Inside this subdigraph take \(b\) arc-disjoint out-branchings rooted at \(r\). Independently take \(b\) arc-disjoint in-branchings rooted at \(r\) in \(D\), and let \(R\) be the union of both families. Overlap **between** the families is harmless. A cut not containing \(r\) receives \(b\) arcs from the first family; a proper cut containing \(r\) receives \(b\) from the second. Also, the second family uses at most \(b\) outgoing arcs at any vertex. Thus, writing \(d=d_D^+(w)\),
\[
d_{D-R}^+(w)
\ge d-\lceil bd/k\rceil-b-4
=\lfloor(1-b/k)d\rfloor-b-4
\ge k-2b-4,
\]
as claimed.

### 3. Counting across sink components

The following counting argument applies whenever the deleted arc set \(F\) is covered by \(f\ge1\) underlying forests. Choose \(t\) distinct sink components of \(D-F\). In each, mark \(m\) pairwise vertex-disjoint objects, each on \(s\) vertices. We will use only single vertices and single edges.

Choose one marked object uniformly and independently in each component. All arcs between different chosen components belong to \(F\). On the \(stm\) marked vertices there are at most \(f(stm-1)\) arcs of \(F\). Each arc between two marked objects in different components survives the selection with probability \(1/m^2\). The expected number of surviving cross-arcs is therefore
\[
\frac{f(stm-1)}{m^2}<\frac{fst}{m}.
\]
For some selection, discarding at most one object per surviving cross-arc leaves **more than \(t-fst/m\)** objects with no arcs between them in \(D\).

We now prove the two parameter bounds.

* **Independence number.** Set \(b=2a\) and suppose \(k\ge12a+3=6b+3\). By (2), each sink component has at least \(4b\) vertices: every out-neighbor in \(D-R\) of a vertex in that component lies in the component. If there were \(b\) sink components, use \(t=b,\ f=2b,\ s=1,\ m=4b\). The count gives more than \(b/2=a\) independent vertices, a contradiction. Apply (1).
* **Induced matching number.** Set \(b=2h\) and suppose \(k\ge36h+3=18b+3\). Each sink component now has minimum internal out-degree at least \(16b-1\), and therefore contains a matching of \(8b\) edges. Indeed, a smaller maximal matching covers at most \(16b-2\) vertices; an uncovered vertex cannot have all its out-neighbors covered. If there were \(b\) sink components, take \(t=b,\ f=2b,\ s=2,\ m=8b\), using matching edges as the objects. More than \(b/2=h\) selected edges have no cross-adjacencies between their endpoints. They form an induced matching in the underlying graph of \(D\), again a contradiction. Apply (1).

### 4. The case \(a\le2\) at connectivity three

Here using (2) would lose too much connectivity. Instead choose three arc-disjoint out-branchings rooted at \(r\) so as to maximize the sum of all vertex depths in the three trees.

Consider the children \(S\) of a vertex in one of the trees. Any arc between two siblings must belong to one of the **other two** trees: otherwise it could replace the parent arc of its head, increasing the depth of that head and its entire subtree. Consequently the underlying graph on \(S\) is covered by two forests. Every nonempty induced subgraph on \(j\) vertices has at most \(2(j-1)\) edges, so this graph is 3-degenerate and hence 4-colorable. Since \(a\le2\), it follows that \(|S|\le8\).

Add three in-branchings at \(r\), arc-disjoint within their own family. As before the union \(R\) is 3-arc-strong, but now
\[
\Delta^+(R)\le 3\cdot8+3=27.
\]
If \(\delta^+(D)\ge44\), every sink component of \(D-R\) has at least 18 vertices. Three such components would allow the count in §3 with \(f=6,\ s=1,\ t=3,\ m=18\). The expected number of cross-arcs is **strictly less than one**, giving an independent triple in \(D\). Thus there are at most two sink components, and (1) finishes the proof. This verifies a case of the prescribed-root Conjecture 30, not just the existence of a good pair with unspecified roots. ([arxiv.org](https://arxiv.org/pdf/2003.02107))

### Two further consequences

**An order-dependent bound without a class restriction.** For an \(n\)-vertex simple digraph and any integer \(q\ge1\), it suffices that
\[
k\ge 2q+5+\lceil n/q\rceil.
\]
Indeed, set \(b=q+1\) in (2). Each sink component has at least \(\lceil n/q\rceil\) vertices, so there are at most \(q<b\) of them. Taking \(q=\lceil\sqrt{n/2}\rceil\) gives the sufficient bound \(2\sqrt{2n}+O(1)\).

**Packing strong spanning subdigraphs.** For every \(p\ge2\),
\[
k\ge p(12a-3)
\quad\Longrightarrow\quad
D\text{ contains }p\text{ arc-disjoint strong spanning subdigraphs}.
\]
Set \(b=p(2a-1)\) and choose \(R\) by (2). Outside \(R\), successively construct \(p\) arc-disjoint spanning in-forests. At each step, use one root per current sink component; choosing arcs that decrease distance to this root set constructs the forest. Before any step the deleted arcs are covered by at most \(f=2b+p-1\) forests. Each previous in-forest has used at most one outgoing arc per vertex. Thus every current sink component has at least
\[
k-2b-p-2\ \ge\ 2f
\]
vertices, since \(k\ge6b+3p\). The count in §3 with \(s=1,m=2f\) rules out \(2a\) sink components. Hence the total number of root occurrences in the \(p\) forests is at most \(p(2a-1)=b\). Pack one out-branching per root occurrence in \(R\). Each in-forest together with its own roots’ out-branchings is strong and spanning, and these \(p\) subdigraphs are arc-disjoint.

The remaining gap is the unrestricted quantifier: when both the order and the induced matching number grow, the argument does not bound the number of sink components by a fixed reserve connectivity. No absolute \(k\), or counterexample to one, follows here.