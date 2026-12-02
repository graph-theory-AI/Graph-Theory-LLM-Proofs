```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I prove that every 6-connected simple graph on n vertices with at least 4n−11 edges is apex or has a K6 minor, and that no counterexample can reach the extremal edge count by a single edge contraction.",
  "would_publish": true,
  "caveats": "The unrestricted conjecture remains open. The density result is new relative to the literature I found; it does not settle all graphs of order 14.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Ken-ichi Kawarabayashi, Serguei Norine, Robin Thomas, Paul Wollan, K6 minors in large 6-connected graphs, arXiv:1203.2192",
    "Ken-ichi Kawarabayashi, Serguei Norine, Robin Thomas, Paul Wollan, K6 minors in 6-connected graphs of bounded tree-width, arXiv:1203.2171",
    "Ryan Odeneal, Andrei Pavelescu, Simple graphs of order 12 and minimum degree 6 contain K6 minors, DOI:10.2140/involve.2020.13.829",
    "Andrei Pavelescu, Elena Pavelescu, Madeline Potter, New minor minimal non-apex graphs, arXiv:2604.03433",
    "On-Hei Solomon Lo, A characterization of graphs with no K3,4 minor, arXiv:2603.27973",
    "Ken-ichi Kawarabayashi, Alexandre Simon, A Rooted Structure Theorem for 5-Connected Graphs and K6-minus-Minors, arXiv:2611.12172"
  ],
  "new_relative_to": "Jørgensen's extremal classification settles the 6-connected case at 4n−10 edges. The argument below settles 4n−11 at every order and, combined with Pavelescu–Pavelescu–Potter's order-13 classification, gives an additional local restriction at order 14."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no proof or disproof of the unrestricted conjecture**. Kawarabayashi–Norine–Thomas–Wollan, Theorem 1.3, proves it for all sufficiently large graphs. There are two material updates to the supplied review. ([arxiv.org](https://arxiv.org/abs/1203.2192))

- **Order 13 is settled.** Pavelescu, Pavelescu and Potter, *New minor minimal non-apex graphs*, Theorem 1, show that the only simple graph of order 13 and minimum degree at least six without a \(K_6\) minor is the cone over the icosahedral graph. The preprint was submitted on **April 3, 2026**, so it predates the May 8 review but was missed by it. The last two edge counts in their proof are handled computationally. ([arxiv.org](https://arxiv.org/abs/2604.03433))
- **There is a new rooted structure theorem, not a resolution.** Kawarabayashi and Simon, submitted **November 9, 2026**, give five configurations for a four-rooted frame in a 5-connected graph (Theorem 10). Their application, Theorem 24, forces \(K_6\) **minus an edge** in a 5-connected nonplanar graph. Lo's Theorem 1.3 already gives that minor under 4-connectivity and minimum degree five. The new information is rooted: one of the five configurations gives an actual \(K_6\) minor when the roots span \(K_4\). The authors identify what is missing for the other configurations and explicitly credit language-model assistance in checking parts of the work. ([arxiv.org](https://arxiv.org/pdf/2611.12172))

I searched both spellings of Jørgensen, the titles of the large-graph and small-order papers, order-14 results, near-extremal edge counts, and AI-assisted proofs, and checked the `openai/math` manuscript overview. One apparent claim, §2.199, “Theorem 108,” in *Fundamental theory of information technology*, invokes induction after a contraction without showing that the contracted graph is 6-connected or that an apex lifts through the contraction. I do not count it as a proof. ([raw.githubusercontent.com](https://raw.githubusercontent.com/openai/math/main/overview.tex))

## Phase 2 — The case one edge below extremality

**Theorem.** Let \(G\) be a finite simple, 6-connected, non-apex graph with no \(K_6\) minor. Write \(n=|V(G)|\) and \(m=|E(G)|\). Then
\[
\boxed{m\le 4n-12.}
\]
Moreover, for **every** edge \(e\), the simple contraction satisfies
\[
\boxed{|E(G/e)|\le 4(n-1)-11.}
\]

The second conclusion is useful even when \(G\) itself is not near extremal. The key is to rule out splitting the universal vertex of an extremal graph. Merely knowing that the contraction is apex would not suffice.

### 1. Splitting the apex of a triangulation

**Lemma 1.** Suppose \(G\) is 6-connected, \(xy\) is an edge, every vertex outside \(\{x,y\}\) is adjacent to \(x\) or \(y\), and \(P=G-\{x,y\}\) is a plane triangulation. Then \(G\) has a \(K_6\) minor.

**Proof.** Put \(A=N(x)-\{y\}\) and \(B=N(y)-\{x\}\). Call either of the following a *contact*:

- a single vertex in \(A\cap B\);
- an edge from \(A-B\) to \(B-A\).

Choose a maximum family \(\mathcal M\) of vertex-disjoint contacts. It has at least five members: by 6-connectivity there are five internally disjoint \(x\)-\(y\) paths other than the edge \(xy\), and the interior of each contains a contact because \(A\cup B=V(P)\).

We need **four contacts whose contraction preserves the triangulation edge count**. Say two contacts conflict if they are opposite edges of an induced 4-cycle in \(P\). We show that \(\mathcal M\) contains four pairwise nonconflicting members.

Draw \(P\) on the sphere. If two contacts conflict on a cycle \(Q\), the cycle has vertices strictly on both sides: otherwise triangulation gives a chord. Each component of \(P-V(Q)\) has a neighbor of \(x\) and a neighbor of \(y\). Indeed, if a component had no neighbor of \(x\), deleting \(V(Q)\cup\{y\}\) would separate it from \(x\); the other assertion is symmetric. Thus each side contains a contact. Since the four vertices of \(Q\) are already occupied by the two conflicting contacts, maximality implies that **each side contains a member of \(\mathcal M\) strictly on that side**.

Now contract all edge-contacts in the drawing, temporarily retaining parallel edges. Keep the vertices representing \(\mathcal M\) and, for each conflicting pair, the two arcs coming from the other two edges of its 4-cycle. This gives a drawing of the conflict graph with each edge doubled. Every resulting 2-cycle has a vertex strictly on each side.

In fact, each side contains an **isolated** vertex of the conflict graph. To see this, choose an inclusion-minimal closed disk bounded by a doubled edge and contained in the given closed side. Its interior contains a vertex. If that vertex were incident with a doubled edge, its two arcs would bound a proper subdisk inside the chosen disk, contradicting minimality.

If the conflict graph contains a triangle, then for each of its three doubled edges take the side not containing the third triangle vertex. These three open disks are disjoint: they are distinct faces of the drawing restricted to the doubled triangle. They supply three isolated vertices, which together with one triangle vertex are independent. If the conflict graph is nonempty and triangle-free, the two sides of any doubled edge supply two isolated vertices; among the at least three remaining vertices, two are nonadjacent. The edgeless case is immediate. This proves the required selection of four contacts.

Return to \(P\) and contract **only** the edge-contacts among these four, simplifying after each contraction. Initially, an edge \(uv\) of \(P\) has exactly two common neighbors: \(P\) is 4-connected since \(G\) is 6-connected, so it has no separating triangle. When it is time to contract a selected edge \(uv\), any common neighbor not arising from an original common neighbor would have to be a previously contracted edge \(ab\), with \(a\) adjacent only to \(u\) and \(b\) only to \(v\) among \(\{u,v\}\). But then \(uvba\) was an induced 4-cycle, contrary to the selection. Thus each contraction loses at most three edges of \(P\).

Consequently, if \(r\) vertices of \(P\) remain, they span at least \(3r-6\) edges. All \(r\) are adjacent to \(x\) or \(y\), and the four selected contacts are now four distinct vertices adjacent to both. Including \(xy\), the resulting simple minor has at least
\[
(3r-6)+(r+4)+1=4(r+2)-9
\]
edges on \(r+2\) vertices. Mader's edge bound forces a \(K_6\) minor. ([link.springer.com](https://link.springer.com/article/10.1007/BF01350657)) \(\square\)

### 2. No single contraction can be extremal

We use two results of Robertson–Seymour–Thomas that apply to **every** hypothetical counterexample \(G\), without any coloring-criticality assumption: by (2.7), each edge lies in at most three triangles; by (4.5)(iv), at most ten vertices belong to a \(K_4\) subgraph. ([thomas.math.gatech.edu](https://thomas.math.gatech.edu/PAP/hadwiger.pdf))

In particular, \(G\) has no vertex \(w\) with at most one nonneighbor. For any \(u\in N(w)\), at least \(d(u)-2\ge4\) neighbors of \(u\) would be common neighbors of \(u,w\).

Let \(e=xy\) and \(H=G/e\). This graph is 5-connected: deleting at most four vertices of \(H\) lifts to deleting at most five vertices of \(G\). If \(H\) attained Mader's bound \(4|V(H)|-10\), Jørgensen's equality classification would make \(H\) a cone over a 4-connected planar triangulation. Indeed, the other construction in the classification is a proper clique-sum over a \(K_4\), impossible in a 5-connected graph. ([msp.org](https://msp.org/involve/2020/13-5/involve-v13-n5-p08-p.pdf))

If the cone vertex is not the contracted vertex, it has at most one nonneighbor back in \(G\), already excluded. If it **is** the contracted vertex, then \(xy\) and \(G-\{x,y\}\) satisfy Lemma 1. Both alternatives are impossible. This proves the single-contraction bound.

### 3. Ruling out \(4n-11\) edges

We first record the local minor construction needed at the last edge count.

**Lemma 2.** If a vertex \(v\) of a 6-connected graph has open neighborhood inducing \(K_{3,3}\), the graph has a \(K_6\) minor.

**Proof.** Write \(L,R\) for the two triples of neighbors and \(D=G-(\{v\}\cup L\cup R)\). Every vertex of \(L\cup R\) has at least two neighbors in \(D\), since it has only four neighbors outside \(D\).

It suffices to find disjoint connected sets in \(D\), one adjacent to two vertices of \(L\), the other to two vertices of \(R\). They give disjoint paths adding an edge within each triple as a minor. The four endpoints then form a \(K_4\); contracting the edge between the unused vertex of \(L\) and the unused vertex of \(R\) gives a fifth branch set, and \(v\) gives the sixth.

If \(D\) is disconnected, each component attaches to all six terminals by 6-connectivity, so two components suffice. If \(d\) is a cut vertex of \(D\), each component of \(D-d\) attaches to at least five terminals, so again two suffice.

Otherwise order \(D\) so that every nonempty prefix and suffix is connected. For \(|D|=2\) this is immediate; otherwise it follows from an \(st\)-numbering of the 2-connected graph \(D\). Take the first prefix that sees two vertices of either triple, say of \(L\), and let \(d\) be its last vertex. The preceding prefix sees at most one vertex of \(R\). But \(D-d\) still sees all three vertices of \(R\), since each has at least two neighbors in \(D\). The suffix strictly after \(d\) therefore sees at least two of \(R\), as required. ([collaborate.princeton.edu](https://collaborate.princeton.edu/en/publications/computing-an-st-numbering/)) \(\square\)

Now let \(t(e)\) be the number of triangles containing \(e\). Simple contraction loses exactly \(1+t(e)\) edges. Section 2 gives, for every edge,
\[
m-1-t(e)\le4(n-1)-11,
\qquad\text{so}\qquad
t(e)\ge m-4n+14.
\]
If \(m\ge4n-11\), the Robertson–Seymour–Thomas upper bound \(t(e)\le3\) forces **\(m=4n-11\) and \(t(e)=3\) for every edge**. ([thomas.math.gatech.edu](https://thomas.math.gatech.edu/PAP/hadwiger.pdf))

It follows that every open neighborhood induces a cubic graph, so every vertex degree is even. Since \(\delta(G)\ge6\) and
\[
\sum_{v\in V(G)}(8-d(v))=8n-2m=22,
\]
there are at least eleven vertices of degree six. At most ten vertices belong to a \(K_4\), so some degree-six vertex \(v\) has a triangle-free neighborhood. Its neighborhood is therefore a triangle-free cubic graph on six vertices, necessarily \(K_{3,3}\): the three neighbors of any one of its vertices are independent and must each be adjacent to both remaining vertices. Lemma 2 gives the contradiction. This proves the theorem. ([thomas.math.gatech.edu](https://thomas.math.gatech.edu/PAP/hadwiger.pdf))

### Consequence at the first unsettled order

An order-14 counterexample must have **42, 43, or 44 edges**, and **every edge must have a common neighbor of degree six**. The edge-count range follows from minimum degree and the theorem. For the second assertion, if \(\delta(G/e)\ge6\), the order-13 theorem of Pavelescu–Pavelescu–Potter makes \(G/e\) the icosahedral cone, with 42 edges. But the single-contraction bound gives at most \(4\cdot13-11=41\). Thus \(G/e\) has a vertex of degree at most five. The merged vertex has degree at least \(6+6-2-3=7\); the only other vertices losing degree are common neighbors of the endpoints, and they lose exactly one. This proves the assertion. ([arxiv.org](https://arxiv.org/pdf/2604.03433))

The remaining gap is concrete: already at order 14 these restrictions do not exclude all three edge counts. At larger orders the single-contraction bound still holds, but a contraction falling below extremality need not have the cone structure used in Section 2.