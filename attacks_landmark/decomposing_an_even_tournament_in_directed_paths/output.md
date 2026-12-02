```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "I construct an ordinary Hamilton decomposition of every odd-order carousel tournament, proving the path conjecture for all its one-vertex deletions and an explicit family of non-almost-regular tournaments obtained from them.",
  "would_publish": true,
  "caveats": "This does not resolve arbitrary even tournaments. Translation-invariance is a separate, stronger condition and is not needed for the path conjecture.",
  "status_check": "partially_advanced",
  "status_sources": [
    "António Girão, Bertille Granet, Daniela Kühn, Allan Lo, Deryk Osthus, Path decompositions of tournaments, arXiv:2010.14158, DOI:10.1112/plms.12480, Theorem 1.3",
    "Allan Lo, Viresh Patel, Jozef Skokan, John Talbot, Decomposing tournaments into paths, arXiv:1902.10775, DOI:10.1112/plms.12328",
    "Viresh Patel, Mehmet Akif Yıldız, Path decompositions of oriented graphs, arXiv:2411.06982",
    "Hongci Liao, Yongju Peng, Guang Li, Yingbin Ma, Cyclic Hamilton Cycle Decompositions of Carousel Tournaments of Order pq, arXiv:2610.07102, Theorem 1.3 and Section 5",
    "Marco Buratti, Alberto Del Fra, Cyclic Hamiltonian cycle systems of the complete graph, DOI:10.1016/S0012-365X(03)00267-X, Theorem 1.1"
  ],
  "new_relative_to": "Girão et al. cover arbitrary sufficiently large even orders. Liao et al. give translation-invariant decompositions for carousels of order pq with primes 7 <= p < q. The construction below covers every odd carousel order without requiring invariance; a second construction completes the invariant classification for products of two distinct odd primes."
}
```

## Phase 1 — Status as of November 30, 2026

I found no proof or counterexample for **all** even tournaments. The strongest general theorem I verified is still Girão–Granet–Kühn–Lo–Osthus, Theorem 1.3, with the sufficiently-large-order hypothesis. I searched for the conjecture under the authors’ names, “consistent tournament,” “path number,” and the equivalent minimum-excess Hamilton-decomposition problem; I also checked recent papers citing the tournament work and the OpenAI mathematics manuscript index. Patel–Yıldız’s results concern random regular graphs and large girth, not the missing tournament orders. ([pure-oai.bham.ac.uk](https://pure-oai.bham.ac.uk/ws/portalfiles/portal/185159179/Proceedings_of_London_Math_Soc_2023_Gir_o_Path_decompositions_of_tournaments.pdf))

There **is** a relevant advance since the May review. Write
\[
R_N=\operatorname{Cay}\bigl(\mathbb Z_N,\{1,\ldots,(N-1)/2\}\bigr)
\]
for the carousel tournament of odd order \(N\). On October 5, 2026, Liao, Peng, Li and Ma posted a proof that \(R_{pq}\) has a translation-invariant Hamilton decomposition for primes \(7\le p<q\). Deleting a vertex gives an optimal path decomposition. Their Section 5 singles out \(p=3,5\) as remaining cases of the **invariant** problem. I also checked an AI-agent Lean result credited to `cclyles`: its actual counterexample is \(N=9\) to the assertion of *translation-invariance at every odd order*. It is not a counterexample to the path conjecture. Indeed, the older undirected theorem of Buratti–Del Fra already rules out that invariance at nontrivial odd prime powers. ([arxiv.org](https://arxiv.org/abs/2610.07102))

## Phase 2 — An all-orders family for the path conjecture

Here is the result stated directly for even tournaments.

**Theorem 1.** Let \(T\) have two vertex lists \(a_1,\ldots,a_m\) and \(b_1,\ldots,b_m\). Suppose both lists induce transitive tournaments in increasing order, and
\[
a_i\longrightarrow b_j\qquad\text{whenever }j\le i.
\]
The \(\binom m2\) other cross-arcs may be oriented arbitrarily. If exactly \(k\) of them point from the \(a\)-list to the \(b\)-list, then
\[
\operatorname{pn}(T)=\operatorname{ex}(T)=m+2k .
\]

The key case is \(k=0\), not the transitive case. It is \(R_{2m+1}-0\), with \(a_i=i\) and \(b_j=m+j\). I will prove the following stronger statement about its regular completion.

**Theorem 2.** For every odd \(N\ge3\), \(R_N\) has a decomposition into directed Hamilton cycles.

### Proof of Theorem 2

Induct on \(N\). If \(N\) is prime, each permitted step by itself gives a Hamilton cycle. Otherwise let \(p\) be the smallest prime divisor of \(N\), write \(N=pM\), and set
\[
h=(M-1)/2,\qquad a=(p-1)/2.
\]
Write a vertex as \(r+pi\), with \(0\le r<p\) and \(i\in\mathbb Z_M\). Call \(r\) its row. The arcs within each row form \(R_M\).

The construction first covers the within-row arcs together with **one** residue class of cross-arcs. Each other residue class is then decomposed independently. The reason to use the *smallest* prime divisor is that any nonzero integer of absolute value less than \(p\) is a unit modulo \(M\).

**1. Cover the within-row arcs and the steps congruent to \(a\bmod p\).** By induction, take a Hamilton decomposition of \(R_M\). For each Hamilton successor permutation \(H\) in it, use the two arc sets with successor maps
\[
(r,i)\mapsto(r,H(i)),\qquad (r,i)\mapsto(r+a\bmod p,H(i)).
\]
The second map is allowed: if \(H(i)-i=d\bmod M\), \(1\le d\le h\), its step is \(a+pd\) without a row wrap and \(a+p(d-1)\) with a wrap.

These two arc sets together decompose into two Hamilton cycles. Choose \(t\in\{1,2\}\) such that neither \(t\) nor \(M-t\) is divisible by \(p\): take \(1\) unless \(M\equiv1\bmod p\), and \(2\) otherwise. At \(t\) inner coordinates \(i\), give the second map to the first cycle; at all other coordinates give it the first map. Give the complementary choices to the second cycle. After \(M\) steps each walk returns to its inner coordinate and shifts its row by \(ta\) or \((M-t)a\). Both shifts generate \(\mathbb Z_p\), so both walks are Hamilton cycles.

As \(H\) varies, exactly one step of residue \(a\) is left at each vertex. Its inner-coordinate increment is \(0\) without a wrap and \(h+1\) with a wrap. In one tour of the \(p\) rows there are exactly \(a\) wraps. Thus the remaining arcs form one Hamilton cycle, since
\[
\gcd\bigl(a(h+1),M\bigr)=1.
\]
Here \(a<p\) and \(2(h+1)=M+1\).

**2. A column-sum criterion for every other residue.** Fix \(s\in\{1,\ldots,p-1\}\setminus\{a\}\). Its steps are \(s+pk\), \(0\le k\le K\), where
\[
K=\begin{cases}h,&s<a,\\ h-1,&s>a.\end{cases}
\]
Take an array with \(p\) rows, each a permutation of \(0,\ldots,K\). In column \(j\), use the step \(s+p\sigma_r(j)\) at every vertex of row \(r\). These columns partition the arcs of residue \(s\). Each column visits all \(p\) rows, and after \(p\) steps its inner coordinate has advanced by
\[
y_j=s+\sum_{r=0}^{p-1}\sigma_r(j).
\]
Thus it suffices to make every \(y_j\) a unit modulo \(M\). If \(M\) is a power of \(p\), no array construction is needed: every individual step of residue \(s\) is already a unit modulo \(N\).

For general \(M\), first make all column sums as close as possible to \(pK/2\). Use \((p-3)/2\) pairs of complementary permutations, so each pair contributes \(K\) in every column. The other three rows are as follows.

* If \(K+1=2u+1\), the first two entries of column \(j\) are \(j\) and \((j+u)\bmod(2u+1)\), using least nonnegative residues. Their sums run through \(u,u+1,\ldots,3u\) once each: the columns before and after the wrap give the two parities. Subtract each sum from \(3u\) to obtain the third permutation.
* If \(K+1=2u\), use \(j\) and \((j+u)\bmod 2u\). In columns \(i,i+u\), \(0\le i<u\), the sum is \(u+2i\) in both. Give those columns third entries \(2u-2-2i\) and \(2u-1-2i\), respectively. The resulting triple sums are \(3u-2\) and \(3u-1\).

Consequently, modulo \(M\),
\[
4y_j\equiv
\begin{cases}
4s-p+\delta_j,&s<a,\\
4s-3p+\delta_j,&s>a,
\end{cases}
\qquad
\delta_j=\begin{cases}0,&K\text{ even},\\ \pm2,&K\text{ odd}.\end{cases}
\]
The integers on the right are odd. For \(s<a\) they have absolute value less than \(p\). For \(s>a\) the same holds with just one possible exception: the value \(-p\) at \(s=(p+1)/2\). This only causes a problem if \(p\mid M\) and \(K=h-1\) is odd.

**3. Repair the exceptional column sums.** We are now in the case \(M=4u+1\), \(s=(p+1)/2\), \(p\mid M\), and \(M\) is not a power of \(p\). In the even-size array above, the \(y_j\)'s in columns \(i,i+u\) are \(pu,pu+1\). Leave the second columns alone. In the first columns, permute the even entries of the third row: replace \(2u-2-2i\) by \(2u-2-2\pi(i)\), where
\[
\pi(i)=(i-c)\bmod u.
\]
This is still a permutation row. The modified \(y_i\) is \(pu+2(i-\pi(i))\), so its quadruple modulo \(M\) is one of
\[
8c-p,\qquad 8c-p+2.
\]
The unmodified columns give \(4-p\), already a unit. It remains to find \(0\le c<u\) making the two displayed integers units.

If \(M\) has a prime factor \(\ell\ge13\), put \(d=M/\ell\). Choose \(0\le c_0<d\) avoiding the two forbidden residues modulo each prime dividing \(d\); this is possible by the Chinese remainder theorem since those primes are odd. Among \(c_0,c_0+d,c_0+2d\), at least one works also modulo \(\ell\): either \(\ell\mid d\) and it was already handled, or these are three distinct residues. All three choices are less than \(3d\le (M-1)/4=u\).

Otherwise all prime factors of \(M\) lie between \(p\) and \(11\). Since \(M\equiv1\bmod4\) has at least two distinct prime factors, \(M\ge21\), so we may take \(c=4\). For \(p=3,5,7,11\), the respective pairs are
\[
(29,31),\quad(27,29),\quad(25,27),\quad(21,23).
\]
In each case neither integer has a prime divisor between \(p\) and \(11\).

This repairs every exceptional column. We have partitioned all arcs, and every part is a directed Hamilton cycle. \(\square\)

### Deduction of Theorem 1

Delete \(0\) from the cycle decomposition of \(R_{2m+1}\). The resulting \(m\) Hamilton paths cover \(R_{2m+1}-0\). Its \(a_i\)'s have signed excess \(+1\) and its \(b_j\)'s have signed excess \(-1\).

Now reverse any of the specified \(k\) arcs \(b_j\to a_i\). Each reversal increases the excess by exactly two: the tail was negative and becomes more negative, and the head was positive and becomes more positive. It increases the path number by **at most** two: cut the path containing the old arc at that arc and include the reversed arc as a one-edge path. This is the arc-reversal observation of Alspach–Mason–Pullman. Iterating gives an upper bound \(m+2k\), equal to the excess lower bound. \(\square\) ([academia.edu](https://www.academia.edu/32658458/Path_numbers_of_tournaments))

## A refinement: exactly which two-prime carousels admit translation-invariance?

Theorem 2 does not assert symmetry. For the orders explicitly left over in the October preprint, one can say more.

**Theorem 3.** For distinct odd primes \(p<q\), \(R_{pq}\) has a Hamilton decomposition invariant under translation by \(1\) **if and only if** \(pq\notin\{15,21\}\).

The case \(p\ge7\) is Liao–Peng–Li–Ma, Theorem 1.3. Here is the argument for the remaining primes. ([arxiv.org](https://arxiv.org/html/2610.07102v1))

**Difference words.** Put \(S=[1,(pq-1)/2]\cap\mathbb Z\). A word of \(d\) distinct steps in \(S\), \(d\mid pq\), is usable if its first \(d\) partial sums, including the empty sum and excluding the terminal sum \(w\), are distinct modulo \(d\), and \(\gcd(w,pq)=d\). Repeating the word \(pq/d\) times gives a Hamilton cycle: each partial sum then visits its entire coset modulo \(d\). The \(d\) translates of this cycle by \(0,\ldots,d-1\) cover all arcs of its \(d\) step sizes exactly once. This is the development criterion used in the preprint. We seek disjoint usable words of lengths \(p,q\) containing all nonunit steps; remaining units give singleton words. ([arxiv.org](https://arxiv.org/html/2610.07102v1))

We need a residue word with controlled repetitions. For a prime \(r=2h+1\ge5\) and any nonzero \(x\bmod r\), there is a Hamilton cycle on the residues whose step multiset **omits \(x\), doubles \(-x,2x\), and uses every other nonzero residue once**. To see this, take the alternating list \(a_1,\ldots,a_h= (1,h,2,h-1,\ldots)\), meaning the permutation obtained by alternating the least and greatest unused entries. Use the cyclic vertex list
\[
0,\ a_1,\ldots,a_h,\ a_h+h,\ldots,a_1+h .
\]
The forward and reverse parts give both signs of \(1,\ldots,h-1\); the other three steps are \(1,h,h\). The omitted step is \(h+1\), and the doubled steps are \(h,1\). Multiplying the vertices by \(2x\) gives the assertion.

**Case \(p=3,\ q\ge17\).** Write \(q=6k\pm1\), \(h=(q-1)/2\), so \(k\ge3\) and \(S=[1,q+h]\cap\mathbb Z\). For the length-\(q\) word, choose the omitted and doubled residues as follows:
\[
\begin{array}{c|c|c}
q & x & -x,\ 2x\pmod q\\ \hline
6k+1 & h+1 & h,\ 1\\
6k-1 & h+2 & h-1,\ 3
\end{array}
\]
The missing residue is above \(h\) and is not divisible by \(3\); both doubled residues are at most \(h\). Thus we can lift the residue word to distinct actual steps and include every multiple of \(3\). Indeed, each small residue \(r\le h\) has lifts \(r,r+q\); take both if doubled, otherwise take the multiple of \(3\) if present, and take \(r+q\) if neither is mandatory. Every used residue above \(h\) has its unique lift.

Among small, undoubled residues \(r\equiv0\) or \(q\bmod3\), this leaves an unused step congruent to \(q\bmod3\) in each class. There are \(2k-2\) such classes in either row of the table. If the chosen word sum vanishes modulo \(3\), switch lifts in one undoubled small class \(r\equiv q\bmod3\); neither lift there is mandatory. This changes the sum by \(q\) up to sign. At least \(2k-3\ge3\) candidate unused steps remain, in distinct classes modulo \(q\). Select two, \(u,v\), with \(u+v\not\equiv0\bmod q\). Then \((q,u,v)\) is a usable length-three word, since its three steps are equal and nonzero modulo \(3\). The length-\(q\) word is usable by construction.

**Case \(p=5,\ q\ge13\).** Again put \(h=(q-1)/2\). The residues modulo \(q\) of the mandatory multiples of \(5\) form \(A=5\{1,\ldots,h\}\), containing one of each pair of opposite nonzero residues. Choose a nonzero \(x\notin A\) to omit in the length-\(q\) word. In particular, its doubled residue \(-x\) lies in \(A\).

For the length-five word take
\[
(v,w,q,2q,u),\qquad u\equiv q,\quad v,w\equiv3q\pmod5 .
\]
Its partial sums before the terminal sum are \(0,3q,q,2q,4q\bmod5\). Choose the units \(u,v,w\) in that order, in distinct classes modulo \(q\), avoiding \(-x,2x\), and with \(u+v+w\ne0\bmod q\). Here are the choice counts: each specified class modulo \(5\) has at least \(h\ge6\) representatives with distinct residues modulo \(q\). For \(u\) remove the nonunit \(q\) and the two forbidden residues. The class for \(v,w\) has no nonunits; even at the last choice at most five residues are forbidden. Thus the five-word is usable.

Every nonzero class modulo \(q\) originally has at least two lifts in \(S\). The five-word removed no lift in a doubled class and at most one in any other nonzero class. We can therefore lift the \(q\)-word with all mandatory multiples of \(5\) included. To ensure its sum is nonzero modulo \(5\), choose a class outside
\[
A\cup\{0,x,-x,2x,\bar u,\bar v,\bar w\},
\]
where bars denote residues modulo \(q\). Such a class exists: among the \(h\) nonzero classes outside \(A\), at most five are excluded, since \(-x\in A\). It is used once, has at least two free lifts, and those lifts differ by \(q\) or \(2q\), nonzero modulo \(5\). One choice works.

**Small positive cases.** The following are ordered step words, so the cases can be checked by partial sums alone.
\[
\begin{array}{c|l|l}
(p,q)&p\text{-word}&q\text{-word}\\ \hline
(3,11)&11,2,5&3,12,13,6,8,4,14,16,9,10,15\\
(3,13)&13,4,7&1,18,9,3,11,14,6,12,15,10,17,8,19\\
(5,7)&6,11,7,14,2&1,9,13,3,15,5,10\\
(5,11)&3,8,11,22,6&1,15,19,2,10,5,12,20,25,7,16
\end{array}
\]
Their terminal-sum pairs are respectively \((18,110),(24,143),(40,56),(50,132)\). In each row the two words are disjoint and contain every nonunit.

**The two negative cases.** Order \(15\) is ruled out even for undirected cyclic Hamilton decompositions by Buratti–Del Fra. For \(21\), an orbit of \(d\) cycles under translation has \(d\mid21\), and \(d\le10\), the total number of cycles. Its stabilizer acts by rotations of a Hamilton cycle, so the first \(d\) positions represent distinct residues modulo \(d\), and the step word repeats after \(d\) positions. Its \(d\) steps must be distinct: a repeated step in one period would use more than \(21\) arcs of that step across the orbit. A singleton orbit uses a unit; an orbit of size \(d>1\) cannot use a multiple of \(d\). ([sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S0012365X0300267X/pdf))

Hence step \(7\) forces a size-three orbit, and step \(3\) forces a size-seven orbit. These exhaust all ten cycles. The size-three word projects to a Hamilton cycle modulo \(3\), so its steps are \(7,u,v\) with \(u,v\) distinct in \(\{1,4,10\}\). The sum of the remaining seven steps must vanish modulo \(7\), requiring
\[
u+v\equiv 1+\cdots+10\equiv6\pmod7.
\]
The three possible sums are \(5,4,0\bmod7\). This proves the obstruction and completes Theorem 3. \(\square\)

In particular, orders \(15\) and \(21\) illustrate the distinction that matters for the original problem: their carousels **must break translation symmetry**, but deleting a vertex still gives the required optimal path decomposition by Theorem 2. The unresolved gap is extending the path construction to even tournaments without the ordered structure of Theorem 1.