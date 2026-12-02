```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "Every connected Cayley graph on a finite group with a nontrivial odd-order abelian subgroup A of index two is Hamiltonian if |A| ≥ e²(e−1)/2, where e is the exponent of A.",
  "would_publish": true,
  "caveats": "The unrestricted conjecture remains open. The mixed-prime case uses the generalized-dihedral theorem in arXiv:1810.13311v3; the prime-power case does not require that preprint.",
  "status_check": "partially_advanced",
  "status_sources": [
    "Benjamin Bedert, Nemanja Draganić, Alp Müyesser, Matías Pavez-Signé, The Lovász conjecture holds for moderately dense Cayley graphs, arXiv:2603.08675",
    "Domagoj Bradač, Matija Bucić, Micha Christoph, Zach Hunter, Oliver Janzer, Alp Müyesser, Hamilton cycles in Cayley graphs of polylogarithmic degree, September 25, 2026 research draft, Theorem 1.1; formalization PALOMAR-2026-09-26-000003",
    "Bowen Li, Abhishek Methuku, A nearly linear bound for the Lovász conjecture, arXiv:2609.38135",
    "Jie Ma, Ziyuan Zhao, Linear circumference in vertex-transitive graphs, arXiv:2610.02053",
    "Florian Lehner, Farzad Maghsoudi, Bobby Miraftab, Cayley Graphs of Order pqrs Are Hamiltonian, arXiv:2607.14440",
    "Jiyong Chen, Jianyu Ou, Yan-Li Qin, Binzhou Xia, Kai Yuan, Hamilton cycles in generalized dihedral Cayley graphs and digraphs, arXiv:1810.13311v3",
    "Farzad Maghsoudi, Dragan Marušič, Bobby Miraftab, Hamilton cycles in vertex-transitive graphs of prime-power order, arXiv:2611.13415",
    "Misa Nakanishi, Proof of Lovász conjecture for odd order, arXiv:2407.00646"
  ],
  "new_relative_to": "Chen–Ou–Qin–Xia–Yuan handle inversion on the abelian subgroup. For undirected graphs the argument below allows an arbitrary involutory action under the stated size–exponent bound, and with no size bound unless the connection set meets A in exactly one inverse pair. I did not find this criterion in the literature."
}
```

## Phase 1 — Status as of November 30, 2026

I found **no proof or counterexample for the unrestricted conjecture**. The intended statement concerns a finite, connected, undirected Cayley graph on at least three vertices. September 25, 2008 was the Open Problem Garden posting date; the cited Rapaport-Strasser paper dates to 1959. Lovász’s question for general vertex-transitive graphs asks for a Hamilton **path**. I checked recent arXiv papers and their references, the AI-assisted work below, and the `openai/math` release overview. ([openproblemgarden.org](https://www.openproblemgarden.org/op/hamiltonicity_of_cayley_graphs))

Three advances materially change the May review:

- **Hamiltonicity at polylogarithmic degree.** The September 25 Bradač–Bucić–Christoph–Hunter–Janzer–Müyesser draft, Theorem 1.1, replaces the \(n^{1-c}\) threshold by \(C(\log n)^{13}/\log\log n\) for sufficiently large Cayley graphs. The GPT-assisted draft has a public Lean formalization directed by Shengtong Zhang. Bucić also reports a \(\log^6 n\) bound in work in preparation; that is distinct from the formalized statement. Neither covers arbitrary bounded degree. ([arxiv.org](https://arxiv.org/abs/2603.08675))
- **Linear circumference without a degree hypothesis.** After the \(n^{1-o(1)}\) bound of Li and Methuku, Ma and Zhao proved in Theorem 1.1 that every connected vertex-transitive graph on \(n\ge3\) vertices has a cycle of length at least \(cn\), and at least \((1-d^{-1/100})n\) for sufficiently large degree \(d\). Their paper credits GPT-6. These are cycle-length bounds, not spanning-cycle results. ([arxiv.org](https://arxiv.org/abs/2609.38135))
- **New exact cases.** Lehner–Maghsoudi–Miraftab, Theorem 1.3, cover every group whose order is the product of four distinct primes. Most relevant here, Chen–Ou–Qin–Xia–Yuan, Theorem 1.3 of the **October 5, 2026 v3**, prove Hamiltonicity even for connected Cayley *digraphs* of generalized dihedral groups of order at least four. This is not the withdrawn 2018 version; the new paper describes how GPT-6 contributed to its proof. Maghsoudi–Marušič–Miraftab’s November preprint treats all connected vertex-transitive graphs of prime-power order; the Cayley case of that order was already known. ([arxiv.org](https://arxiv.org/abs/2607.14440))

I do not use Nakanishi’s odd-order claim. In the proof of Theorem 3.1, the last step asserts that reversing cycle contractions gives a Hamilton cycle. It does not establish that the edges entering and leaving each contracted cycle can be joined by a spanning path of that cycle. This endpoint issue is precisely what the lifting argument below checks. ([arxiv.org](https://arxiv.org/abs/2407.00646))

## Phase 2 — An index-two theorem

**Theorem.** Let \(A\) be an abelian subgroup of index two in a finite group \(G\), with \(|A|>1\) odd. Put \(e=\exp(A)\). If
\[
                         |A|\ \ge\ \frac{e^2(e-1)}2,
\]
then every connected undirected Cayley graph of \(G\) has a Hamilton cycle.

More generally, **without any size hypothesis**, a counterexample on such a \(G\) must have \(S\cap A=\{a,-a\}\) for some \(a\), where \(S\) is the inverse-closed connection set and \(A\) is written additively.

In particular, the theorem covers \(A=(\mathbb Z/k\mathbb Z)^d\) for every odd \(k\ge3\) and \(d\ge3\), whatever the action of the other coset on \(A\). For example, the action on \(\mathbb F_p^4\) can fix two coordinates and negate two. This gives groups that are neither abelian nor generalized dihedral, and the conclusion holds for **every** generating set. For elementary abelian \(A\) of ranks one and two, the orders \(2p\) and \(2p^2\) were already covered by the small-order results. ([arxiv.org](https://arxiv.org/pdf/1810.13311))

### Proof

Choose an involution \(t\in G\setminus A\); one exists by Cauchy’s theorem since \(|A|\) is odd. Write \(\sigma(a)=tat^{-1}\). Identify the two layers of the graph by \(x_0=x\) and \(x_1=xt\), for \(x\in A\). Set
\[
 R=S\cap A,\qquad D=\{d\in A:dt\in S\}.
\]
The steps within layer 0 are \(R\), those within layer 1 are \(\sigma(R)\), and the crossing edges are
\[
                         x_0\sim(x+d)_1 \qquad(d\in D).
\]
The distinction between \(R\) and \(\sigma(R)\) is why the generalized-dihedral theorem does not apply directly.

**1. Reduce to a cycle of pairs of cosets.** Put
\[
 H=\langle R\rangle,\qquad J=\sigma(H),\qquad U=H+J,\qquad m=[A:U].
\]
Collapse each \(U\)-coset in each layer and discard loops. The resulting graph is connected and has only crossing edges, with shifts \(D\bmod U\). It is a Cayley graph on the generalized dihedral group of \(A/U\): use the reflections with those shifts as generators. Thus, for \(m>1\), it has a Hamilton cycle by Chen–Ou–Qin–Xia–Yuan, Theorem 1.3. If \(R=\varnothing\), this is the original graph and we are done. ([arxiv.org](https://arxiv.org/pdf/1810.13311))

For \(R\ne\varnothing\), orient the quotient cycle and write its successive steps, starting in layer 0, as
\[
                  d_1,-f_1,d_2,-f_2,\ldots,d_m,-f_m,
                  \qquad d_i,f_i\in D,
\]
choosing lifts of the shifts to \(A\). When \(m=1\), use one edge out and back, taking \(d_1=f_1\). In either case
\[
                             z=\sum_{i=1}^m(d_i-f_i)\in U.
\]

Each \(d_i\) pairs a lower coset with an upper coset. These \(m\) pairs partition the vertices. In a pair, retain the internal edges and just the matching of shift \(d_i\). After translating the two coordinate origins, the resulting graph is the same graph \(Y\) for every pair: its layers are two copies of \(U\), with steps \(R,\sigma(R)\) respectively and matching \(x_0\sim x_1\).

Define the set of attainable endpoints
\[
 E=\{y\in U:Y\text{ has a spanning path from }0_0\text{ to }y_1\}.
\]
The precise lifting condition we need is
\[
                  -z\in \underbrace{E+\cdots+E}_{m\ \mathrm{summands}}. \tag{1}
\]
Indeed, entering pair \(i\) at coordinate \(x\), we can leave at \(x+d_i+y_i\) for any \(y_i\in E\), by translating the corresponding path. The edge of shift \(-f_i\) then enters the next pair. Condition (1) closes the tour at its starting vertex. Every pair was traversed by one spanning path, so the cycle is simple and spanning. For \(m=1\) the path has more than two vertices, so its closing edge is not an edge of the path.

**2. Two or more internal inverse pairs.** Suppose \(|R|\ge4\). I claim \(E=U\). In the lower layer call the \(H\)-cosets *rows*, and in the upper layer call the \(J\)-cosets *columns*. Each row and column is Hamilton-connected by the Chen–Quimpo theorem: it is a connected abelian Cayley graph of degree at least three and is nonbipartite, since a nonzero generator has odd order. Every row meets every column in coordinates, by \(H+J=U\); thus the matching supplies an edge between each such pair. ([link.springer.com](https://link.springer.com/chapter/10.1007/BFb0091805))

Fix the desired terminal coordinate \(y\). There are \(r=[U:H]=[U:J]\) rows and as many columns. If \(r=1\), choose \(w\in U\setminus\{0,y\}\). Traverse the row from \(0\) to \(w\), cross at \(w\), and traverse the column from \(w\) to \(y\), using spanning paths.

Otherwise \(r\ge3\), since \(r\) is odd. Order the rows and columns alternately, using each once, starting with the row of \(0\) and ending with the column of \(y\). Choose the first column different from both the column of \(0\) and the terminal column. Independently, choose the last row different from both the row of \(y\) and the starting row. Fill the remaining positions arbitrarily.

Take one matching edge between each two consecutive components in this order. In every intermediate row the two selected endpoints are distinct because they belong to different columns; the same argument applies in every intermediate column. The first and last choices ensure distinct endpoints there as well. Hamilton-connectedness now supplies the spanning paths joining them. This proves \(y\in E\), hence \(E=U\) and (1) holds.

**3. Exactly one internal inverse pair.** Write \(R=\{a,-a\}\), \(b=\sigma(a)\), and \(h=|a|=|b|\), where \(|a|\) denotes element order. Here
\[
 H=\langle a\rangle,\qquad J=\langle b\rangle,\qquad
 r=[U:H]=[U:J],\qquad |U|=hr.
\]
The quotient \(U/H\) is generated by \(b+H\), and \(U/J\) by \(a+J\); in particular \(r\mid h\).

The rows and columns are now cycles, so arbitrary prescribed endpoints are not available. The following four sign choices give enough endpoints:
\[
 T_r=\{(r-1)\eta+\epsilon:\eta,\epsilon\in\{-1,1\}\},
 \qquad
                         T_r a+T_r b\ \subseteq E. \tag{2}
\]

To verify (2), traverse one full row, cross, traverse one full column, and cross back unless this was the last column. A row can be traversed with net displacement \(+a\) or \(-a\): delete the edge between the desired endpoints of its cycle. A column similarly allows \(+b\) or \(-b\).

Use sign \(\epsilon\) in the first row and a fixed sign \(\eta\) in the remaining \(r-1\) rows. Independently, use a fixed sign \(\theta\) in the first \(r-1\) columns and sign \(\delta\) in the last. For \(1\le j\le r\), the \(j\)-th row and column visited have indices
\[
                (j-1)\theta b \pmod H,\qquad
                \bigl(\epsilon+(j-1)\eta\bigr)a \pmod J,
\]
respectively. Each list exhausts its quotient exactly once. Thus this really is a spanning path, and its displacement is
\[
             \bigl((r-1)\eta+\epsilon\bigr)a+
             \bigl((r-1)\theta+\delta\bigr)b,
\]
as asserted.

There are two useful consequences.

- If \(m\ge h-1\), then \(mE=U\), where \(mE\) denotes the \(m\)-fold sumset. Indeed \(\{r,r-2\}\subseteq T_r\), so the attainable coefficient sums include \(mr-2j\) for \(0\le j\le m\). These exhaust all residues modulo the odd integer \(h\). The coefficients of \(a\) and \(b\) can be chosen independently, and \(a,b\) generate \(U\).
- If \(r=h\), already \(2m\ge h-1\) suffices: modulo \(h\), \(T_r\) contains \(0,2,-2\). Its \(m\)-fold sumset contains \(2j\) for \(-m\le j\le m\), again exhausting all residues.

Finally \(h\le e\), so the hypothesis gives
\[
                 m=\frac{|A|}{hr}\ \ge\ \frac{h(h-1)}{2r}.
\]
For \(r=h\) this is the second sufficient condition. For \(r<h\), the integer \(h/r\) is odd and at least three, so \(m\ge h-1\). In both cases (1) holds. Since \(R\) is inverse-closed in a group of odd order, the empty, single-pair, and multiple-pair cases exhaust the possibilities. \(\square\)

**Dependence and remaining gap.** When \(A\) is a \(p\)-group, the quotient step has an older independent justification. Translate its upper layer so that one shift is zero. The remaining shifts generate \(A/U\) by connectivity. Witte’s directed \(p\)-group theorem gives a directed Hamilton cycle using their negatives; expand each step \(x\to x-d\) into \(x_0\to x_1\to(x-d)_0\). Thus the prime-power-subgroup cases above do not depend on the October preprint. ([deductivepress.ca](https://deductivepress.ca/dmorris/graphtheory))

Even within the odd abelian index-two setting, the proof leaves a specific obstruction: a single internal pair with too few pairs of cosets for the endpoint sums in (2) to absorb \(z\). It does not show that such graphs are non-Hamiltonian, and it gives no reduction of arbitrary finite groups to the index-two setting.