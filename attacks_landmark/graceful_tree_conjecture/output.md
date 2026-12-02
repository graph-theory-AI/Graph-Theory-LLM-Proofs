```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Every tree with h ≥ 1 internal vertices and at least 400000 h^(2+log_2 3) edges is graceful.",
  "would_publish": true,
  "caveats": "This is a sufficient condition for leaf-rich trees, not a resolution of the general conjecture. The new bound has a paper proof below, not a machine-checked proof.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Akram Younso, Polynomial thresholds for graceful leaf extensions of arbitrary trees, hexagon:2611.01141v1, Theorem 1 and Corollary 4",
    "Akram Younso (project contact), A finite certificate for graceful labelings of subcubic lobsters, hexagon:2611.01156v1, Theorem 1",
    "Obinna Okechukwu, Graceful supertrees with at most 2m-diam(T) edges, arXiv:2611.01340, Theorem 1.1",
    "Songling Shan and Yucheng Zhong, Graceful Labeling of Two Families of Spiders, arXiv:2605.14295",
    "JenW1N, Graceful labelings of trees with one vertex of degree four and one of degree three, Conjectures.io result 16b0de31-98a9-4867-8e45-b2f65d4b1712",
    "JenW1N, Graceful three-degree-3 trees, Conjectures.io result c875252a-a6d8-4720-95e1-f773f3c87717",
    "A. Panpa, S. Imnang and T. Wasuanankul, Graceful Labeling of Spider Graphs With at Most Five Legs, DOI:10.1155/jama/5826777",
    "Shoham Letzter, Alexey Pokrovskiy and Ella Williams, On the gracesize of trees, arXiv:2511.11331v2",
    "Parikshit Chalise, Antwan Clark and Edinah K. Gnang, Every tree on n edges decomposes K_{nx,nx} and K_{2nx+1}, arXiv:2409.01981v3, withdrawal notice",
    "Edinah K. Gnang, A proof of the Kotzig-Ringel-Rosa Conjecture, arXiv:2202.03178v3"
  ],
  "new_relative_to": "Younso's November 2026 uniform threshold of 3,955,201 n^7 edges for arbitrary prescribed leaf attachments to an n-vertex core. The bound below is 400,000 n^(2+log_2 3), and two attachment sites with at least 24,000 n requested leaves each suffice regardless of the other demands."
}
```

## Phase 1 — Status as of November 30, 2026

**I found advances, but no verified proof or counterexample for all trees.** I searched for recent graceful-tree proofs, withdrawals, gracesize and leaf-extension papers, followed the references to the asymptotic results in Okechukwu’s paper, and checked the OpenAI math overview and AI-assisted proof publications. A consequential update to the supplied review is that **Chalise–Clark–Gnang withdrew arXiv:2409.01981 on September 1, 2026**, explicitly identifying an error in the proof of their Composition Lemma 4.3 based on arXiv:2202.03178v2. That is not a withdrawal of Gnang’s separate v3, but I found no verification of that manuscript that would justify declaring the conjecture solved. Letzter–Pokrovskiy–Williams’s July 31 revision still proves an asymptotic gracesize result, not exact gracefulness. ([arxiv.org](https://arxiv.org/abs/2409.01981))

The advances include:

- **Exact families.** Shan–Zhong prove, among other results, gracefulness for spiders with at most three legs longer than two. Two Conjectures.io artifacts report proofs for the five-leaf branching patterns \((4,3)\) and \((3,3,3)\), where the entries are the degrees exceeding two. Together with Panpa–Imnang–Wasuanankul’s five-leg spider theorem, the reported results cover all five-leaf trees: the excess degrees at branch vertices must sum to three. I did not rerun the formal artifacts. ([arxiv.org](https://arxiv.org/abs/2605.14295))
- **Graceful supertrees.** Okechukwu’s Theorem 1.1 constructs a graceful tree containing a given \(m\)-edge tree \(T\), with at most \(2m-\operatorname{diam}(T)\) edges. The distinction is that the containing tree, not necessarily \(T\), gets the graceful labeling. ([arxiv.org](https://arxiv.org/pdf/2611.01340))
- **November 27 AI-produced results.** One Younso project reports a finite certificate covering every subcubic lobster. The other, and the starting point below, proves that **any prescribed leaf extension** of an \(n\)-vertex tree is graceful once its final edge count reaches \(3{,}955{,}201n^7\). Its project repository reports a Lean formalization of the graph-level theorem. I inspected the papers and proof documentation, not a local replay. ([hexagonmath.org](https://hexagonmath.org/pdf/2611.01156v1))

## Phase 2 — A smaller threshold for prescribed leaf extensions

Let \(H\) be a tree on \(n\) vertices. For each \(v\in V(H)\), prescribe \(a_v\ge0\) new leaves adjacent to \(v\). Write \(T\) for the resulting tree and \(N=n-1+\sum_v a_v\) for its edge count.

**Theorem.** Put \(\rho=\log_2 3\). Either of the following conditions suffices for \(T\) to be graceful:

1. \(N\ge 400{,}000n^{2+\rho}\).
2. Two distinct vertices of \(H\) each have at least \(24{,}000n\) prescribed leaves.

Thus the exponent in the uniform bound drops from \(7\) to \(2+\log_2 3\approx3.585\). No labeling assumption on \(H\) is made. Taking \(H\) to be the subtree induced by the internal vertices gives the result in the JSON block.

The proof retains Younso’s distinction between one and two large attachment sites. The improvement comes from **how the initial rooted tree is labeled**. We arrange that division by two occurs only in branches that are about to terminate. With signs allowed this gives a linear bound on all label magnitudes. With positive labels, a subtree-size inequality gives the exponent \(\log_2 3\). The sibling-pair and three-edge-path identities themselves are not new. ([hexagonmath.org](https://hexagonmath.org/pdf/2611.01141v1))

### 1. Two rooted labeling bounds

Call a labeling \(f\) of a rooted tree **signed-consistent** if the root has label zero, the other vertex labels have distinct nonzero absolute values, and
\[
 \bigl\{|f(x)-f(y)|:xy\in E\bigr\}
 =
 \bigl\{|f(x)|:x\ne\text{root}\bigr\}
\]
as multisets. When all labels are nonnegative, this is the consistent range-relaxed labeling used by Superdock: every unused positive label can then be assigned to a new leaf at zero, supplying its own difference. ([arxiv.org](https://arxiv.org/html/1403.1564v1))

**Lemma 1.** Let \(K\) be a rooted tree on \(s\) vertices.

- It has an integer signed-consistent labeling with \(|f|\le800s\).
- For every integer \(D\ge100s\), it has a nonnegative integer consistent labeling in which every nonroot label belongs to
  \[
  [\,4D,\;4D(s^\rho+1)\,].
  \]

**Proof.** We first label with rationals and multiply by four at the end. Children of the zero root receive freely chosen labels. At a nonzero label \(p\), the following operations reproduce the magnitudes of their new labels as their edge differences:
\[
\begin{array}{c|c}
\text{new vertices}&\text{labels}\\ \hline
\text{two children of }p&y,\ p-y\\
\text{three successive vertices on a path from }p&y,\ p-y,\ p-2y\\
\text{one child of }p&p/2 .
\end{array}
\]
In the path operation the differences, in order, are \(|p-y|,|p-2y|,|y|\).

Here is the rule for choosing the operations. At a vertex, pair off its pending child subtrees, leaving a smallest one unpaired if their number is odd. For the unpaired child \(u\):

- If all children of \(u\) are leaves, give \(u\) label \(p/2\). Label its children in pairs, giving a last unpaired leaf label \(p/4\). This finishes the branch, including the case that \(u\) itself is a leaf.
- Otherwise choose a child \(v\) of \(u\) of largest subtree size. It is not a leaf. Choose a child \(w\) of \(v\), and use the three-edge operation on \(p,u,v,w\). Recurse at \(u,v,w\) on precisely the child subtrees not yet entered.

Also recurse below the children assigned by ordinary pairs. These instructions consume each edge exactly once.

There is a common collision check for both constructions. Call the outputs of a free choice **free labels**; the labels obtained by halving are not free. Each free label starts at most one chain of forced halvings, of length at most two. Consequently, when choosing free labels it suffices to avoid zero and all ratios
\[
 \pm 2^j,\qquad -2\le j\le2,
\]
between a new and an old free label or between two free labels of the current operation. Each forbidden equality rules out at most one value of \(y\): the new expressions have nonzero slopes and no two are proportional as affine functions, since \(p\ne0\). With at most three new expressions, at most \(30s+33\) choices are ruled out, including zeros. Thus any interval offering \(D\ge100s\) integer choices suffices. All magnitudes are then distinct. Also, denominators divide four: a halved child has only leaves below it, and a twice-halved child is a leaf.

For the **signed bound**, put \(D=100s\). At the root choose integers in \([1,D]\); elsewhere choose \(y\) of the sign of \(p\) with \(1\le |y|\le D\). If \(|p|\le2D\), both \(|p-y|\) and \(|p-2y|\) are at most \(2D\). Induction and multiplication by four give \(800s\).

For the **positive bound**, the issue is to keep \(p-2y\) large enough for the subtree below it. For a forest \(F\) of pending child subtrees with sizes \(a_1\ge a_2\ge\cdots\), define
\[
 Q(F)=
 \begin{cases}
  1,&F=\varnothing,\\
  (1+a_1)^\rho,& |F|=1,\\
  1+a_1^\rho+a_2^\rho,& |F|\ge2 .
 \end{cases}
\]
Always \(Q(F)\le (1+\sum_i a_i)^\rho\). We maintain \(p\ge DQ(F)\). At the zero root, choose the label of each child of subtree size \(a\) in \([Da^\rho,D(a^\rho+1)]\).

For a pair of subtree sizes \(a,b\), choose \(y\in[Da^\rho,D(a^\rho+1)]\). Then \(p-y\ge Db^\rho\), so both child budgets hold. For an unpaired subtree of size \(a\), we have \(p\ge D(1+a)^\rho\). This is immediate for a sole subtree; otherwise it follows from \(Q(F)\ge1+2a^\rho\ge(1+a)^\rho\). The last inequality is equality at \(a=1\), and its left side grows faster for \(a\ge1\), since \(2^{\rho-1}<2\).

In the terminating case, if \(u\) has \(d\) leaf children, the available \(p\) is at least \(D(2+d)^\rho\). Thus \(p/2\ge D\), and \(p/4\ge D\) if \(d\ge1\). When a pair of leaves is needed, \(d\ge2\), so \(p/2\ge 4^\rho D/2=9D/2\); the pair parameter may be chosen throughout \([D,2D]\).

It remains to check the three-edge operation. Write \(t\) for the subtree size of \(v\), \(F'\) for the other child subtrees of \(u\), and \(S\) for their total size. The budget available at \(p\) is at least \(Dk^\rho\), where \(k=2+t+S\). The key inequality is
\[
 k^\rho\ \ge\ t^\rho+2Q(F')+2. \tag{1}
\]
Indeed, for \(x\ge z\ge0\),
\[
 (x+z)^\rho-x^\rho\ge 2z^\rho
\]
by monotonicity in \(x\) and \(2^\rho=3\). If \(F'\) is empty, apply this twice with \(z=1\). If \(F'\) consists of one subtree of size \(a\), use \(t+1\ge a+1\) to obtain
\[
 k^\rho\ge(t+1)^\rho+2(a+1)^\rho\ge t^\rho+2+2Q(F').
\]
If it contains at least two subtrees, each of size \(a_i\le t\), adding them successively to \(t\) gains at least \(2\sum_i a_i^\rho\); the final two unit increments gain at least four. This proves (1).

Now choose
\[
 DQ(F')\le y\le D(Q(F')+1).
\]
The label \(y\) pays for the pending forest at \(u\), while \(p-y\) and \(p-2y\) are both at least \(Dt^\rho\), enough for what remains at \(v\) and \(w\). This proves the invariant. Every free interval had at least \(D\) integer choices, and all descendant labels stay between \(D\) and their original root-child maximum. Scaling by four proves the lemma. \(\square\)

### 2. Two large attachment sites

We prove condition 2 first. Call the two sites \(u,v\), and set \(B=2400n\); each has at least \(10B\) requested leaves. At each *other* site of positive demand, include in the initial tree one requested leaf if its demand is odd, two if it is even. The resulting tree \(K\) has at most \(3n\) vertices, and the unfilled demands away from \(u,v\) are even.

Let \(P\) be the largest even integer at most \(N-B\). Then \(B\le N-P\le B+1\) and \(P>4B+2\). The intended labels of \(u,v\) are \(0,P\). The construction below uses Younso’s path-restoration and pair-transfer ideas. The difference is that Lemma 1 puts **every** signed label of the auxiliary tree in \([-B,B]\); no special control of selected residues is needed. This leaves the entire middle interval free. ([raw.githubusercontent.com](https://raw.githubusercontent.com/Aky-lab/graceful-leaf-threshold-preprint/main/polynomial.tex))

**Labeling \(K\).** In each auxiliary rooted tree below use the signed part of Lemma 1. Lift a positive signed label \(z\) to \(z\), and a negative one to \(P+z\). Thus a magnitude \(j>0\) occupies one of the two slots
\[
 U_j=\{j,P-j\},\qquad 1\le j\le B.
\]
The unsigned residue class of an edge length is preserved by this lift.

- **\(u,v\) adjacent.** Contract their edge to the zero root, label the quotient, and restore \(u,v\) with labels \(0,P\). Their edge supplies \(P\). For every other occupied magnitude class \(j\), exactly one slot of \(U_j\) is occupied and exactly one edge length is congruent to \(\pm j\bmod P\).
- **\(u,v\) nonadjacent.** Let \(w\) be the neighbor of \(u\) on their path. If \(w\) has a neighbor \(z\notin\{u,v\}\), delete \(uw\), contract \(wz\), and identify \(u,v\) to form the root. This is a tree: the deletion separates \(u,v\), and the identification joins the two components. Negate the signed labeling if necessary so the contracted \(wz\) has label \(t>0\). Restore
  \[
    f(u)=0,\quad f(v)=P,\quad f(z)=t,\quad f(w)=P+t .
  \]
  The two restored edges \(uw,wz\) supply \(P+t,P\), exactly the two additional positive slots. All other edges retain their quotient classes, once each.
- **The remaining case** is the path \(u,w,v\) with \(\deg_K(w)=2\). Suppose there is a two-edge path \(u,x,y\) away from \(w\), interchanging \(u,v\) if necessary. Replace the five-vertex subtree by a root \(R\) adjacent to a mark \(Z\). Attach outside components formerly incident to \(u,v\) at \(R\), and those incident to \(w,x,y\) at \(Z\). Each such component attaches only once, so the auxiliary graph is a tree. Give the mark a positive signed label \(t\) by global negation if needed. Restore labels, in the order \(u,w,v,x,y\), as
  \[
     0,\quad P-t,\quad P,\quad P+t,\quad t.
  \]
  For each outside component attached at \(w\), negate its signed labels before lifting, since \(w\) now represents \(-t\). Thus all outside edges retain their unsigned classes. The four displayed subtree edges have lengths \(P-t,t,P+t,P\), exactly its four positive slots. In particular \(U_t\) is filled on both the vertex and difference sides; all other occupied ordinary classes occur singly.
  
  If neither end has such a two-edge side path, \(K\) consists just of \(u,w,v\) and leaves at \(u,v\). No other site can have unfilled demand: its reserved leaf would have provided either a spare neighbor of \(w\) or a two-edge side path. The final tree therefore has this same shape. With \(a,c\) leaves at its two ends, label the ends \(0,1\), their common neighbor \(c+2\), the leaves at \(1\) by \(2,\ldots,c+1\), and the leaves at \(0\) by \(c+3,\ldots,c+a+2\). This is graceful directly.

**Filling the boundary.** In the nonterminal constructions, set aside the matched slot and length \(P\), and also \(P+t\) when present. For a singly occupied class \(j\), its ordinary length is \(j,P-j\), or \(P+j\). In the last event the slot \(P+j\) is free: the only possible occupied slot above \(P\) is \(P+t\), and the only edge capable of length \(P+t\) already supplies that special length. Assign slot \(P+j\) to a leaf at \(v\). Its length is \(j\), and the high slot now matches the previously used high length.

Each singly occupied \(U_j\) now has one of its two lengths. Assign its other slot to \(u\) or \(v\) to give whichever length is missing. For empty \(U_j\) put both slots at \(u\); a doubly occupied \(U_j\) was already complete. Put all still unused slots above \(P\) at \(u\). Finally assign \(P/2\), which is unused, to \(v\) if its remaining demand is odd and to \(u\) otherwise. Either choice supplies length \(P/2\).

This stage spends at most \(2B+(N-P)+1\le3B+2\) leaves in total. Write \(a,c\) for the remaining demands at \(u,v\). In particular \(a\ge4B,\ c\ge2B\), and \(c\) is even. The unused slots and the missing lengths are now exactly the same intact pairs
\[
 \{i,P-i\},\qquad i\in I=[B+1,P/2-1]\cap\mathbb Z .
\]

**Filling the middle.** Every secondary site is either high, of label \(P+d\) with \(|d|\le B\), or low, of label \(\ell\le B\). Let the residual demands of these two groups total \(2h\) and \(2l\), respectively. Then
\[
 2|I|=a+c+2h+2l.
\]
In particular \(a\) is even. Choose disjoint consecutive subintervals of \(I\) of lengths \(h+2B\) and \(l+B\); the inequalities on \(a,c\) guarantee room.

In the first interval provisionally put both slots of each pair at \(u\). List the high-site offsets \(d\) in decreasing order, with one occurrence per requested *pair* of leaves. For the \(h\) occurrences use consecutive indices \(x\), starting \(B\) past the left endpoint, and put \(y=x-d\). Reassign slots \(x,P-y\) to the site \(P+d\). Their sum is \(P+d\), so their differences are their previous lengths interchanged. Both indices stay inside the interval; both \(x\) and \(y\) strictly increase. Hence no slot is reassigned twice. Exactly \(4B\) leaves remain at \(u\) in this interval.

In the second interval provisionally put all pairs at \(v\). Do the same for low labels \(\ell\) in decreasing order, now with \(y=x-\ell\) and \(x\) starting \(B\) past the left endpoint. Moving \(x,P-y\) to \(\ell\) changes their lengths from \(P-x,y\) to \(y,P-x\). The same monotonicity check applies. Exactly \(2B\) leaves remain at \(v\) there.

All remaining intact pairs can be assigned whole to either end. Use them to meet \(a-4B\) and \(c-2B\), both nonnegative and even. This realizes the prescribed tree, uses every slot, and supplies each length once. Condition 2 follows.

### 3. One large attachment site and the uniform bound

Choose \(u\) of maximum demand. If condition 2 does not apply, the sum of all demands away from \(u\) is at most \(24{,}000n^2\). Include one requested leaf at each odd-demand site other than \(u\). The prepared tree has order \(s\le2n\); let \(L\le24{,}000n^2\) be the total residual demand away from \(u\), now even at each site. A singleton prepared tree gives a star, so assume \(s\ge2\).

Apply the positive part of Lemma 1 with root \(u\) and \(D=100s+L\). Every positive label is at least \(4D\), and the largest is at most
\[
 4D(s^\rho+1)
 \le 4(200n+24{,}000n^2)(3n^\rho+1)
 \le 387{,}200n^{2+\rho}
 \le N
\]
under condition 1.

At a secondary site of label \(p\) needing \(2b\) leaves, consider the \(\lfloor(p-1)/2\rfloor\) disjoint pairs \(\{x,p-x\}\) with \(1\le x<p/2\). There are at least \(2D-1\ge s+L\) candidates. At most \(s-1+L-2b\) positive slots have been occupied so far, each spoiling at most one candidate at this site. Thus \(b\) intact pairs can be assigned. Their edge differences reproduce the assigned slots in reverse order. Repeat at every secondary site.

The occupied positive slots still agree exactly with the used differences. Their complement in \(\{1,\ldots,N\}\) has size \(a_u\); assign it to the requested leaves at zero. This proves condition 1 and the theorem. \(\square\)

**What remains open.** In any tree of order at least three, the internal vertices induce a nonempty tree and every other vertex is a leaf adjacent to it. The theorem therefore forces a counterexample with \(N\) edges to have **more than \((N/400{,}000)^{1/(2+\log_2 3)}\) internal vertices**. It gives no contradiction when the number of internal vertices is comparable to \(N\); in particular it does not settle arbitrary bounded-degree trees.