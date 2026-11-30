```json
{
  "verdict": "partial",
  "confidence": "high",
  "one_line": "If M is Inan's 700-coordinate certificate size, its rate can already be attained in 350 coordinates, and a different construction in 700 coordinates gives strictly more than M words.",
  "would_publish": false,
  "caveats": "The exact capacity and the Lovász upper bound are untouched. I use Inan's archived input gadgets; I inspected the construction and rule tables but did not independently rerun the full upstream certificate.",
  "status_check": "partially_advanced",
  "status_sources": [
    "L. Lovász, On the Shannon Capacity of a Graph, DOI:10.1109/TIT.1979.1055985",
    "S. Polak and A. Schrijver, New lower bound on the Shannon capacity of C7 from circular graphs, arXiv:1808.07438",
    "N. Itty, C. D. Rosin, C. Carstensen and D. Reichman, Improved lower bounds for the Shannon capacity of odd cycles, arXiv:2607.21517",
    "Y. Gao, A Recursive Construction Improving the Lower Bound on the Shannon Capacity of C7, arXiv:2607.27869",
    "P. Buys, S. Polak and J. Zuiddam, Lean-verified lower bounds for the Shannon capacity of odd cycles, arXiv:2607.29681 and accompanying Lean repository",
    "R. Tandon, Strengthening Recursive Constructions for Zero-Error Shannon Capacity, arXiv:2608.30273",
    "O. Stavriianov, Searching the recursion tree improves the lower bound on the Shannon capacity of C7, DOI:10.5281/zenodo.22728595",
    "L. Tang, C9: Theta(C_7) >= 3.258838705444608, certificate commit b5d6c2c2c981f89f5c62f3db9d26dab045464f81",
    "A. Röhrig, A dimension-680 lower bound for the Shannon capacity of the 7-cycle, certificate commit 812a0aa62e5ca32d6c3d09efa98045dca0bc6489",
    "E. Inan, Certificates for new lower bounds on the Shannon capacity of C7 and C13, DOI:10.5281/zenodo.24517880",
    "C. O'Neill, M. Kirkby, Astra and Fable, The fourth strong power of the seven-cycle has independence number at most 112, preprint dated November 24, 2026"
  ],
  "new_relative_to": "Inan's M^(1/700) = 3.2588405876641976... . The overlap in the S3b rule gives a strictly better lower bound at the same blocklength, as well as the stronger asymptotic expression (4) below."
}
```

## Phase 1 — Status as of November 30, 2026

**I found no exact determination of \(\Theta(C_7)\).** The strongest prior lower bound I found is Inan’s \(M^{1/700}=3.2588405876641976\ldots\), where \(M\) is the 360-digit integer in `c7/certificate.txt`. The best upper bound I found is still Lovász’s \(\vartheta(C_7)=7\cos(\pi/7)/(1+\cos(\pi/7))=3.3176672\ldots\). Here and below \(\Theta\) denotes capacity, not the Lovász number. The extra division by \(k\) in the question’s definition does not change the limit, since \(k^{1/k}\to1\). ([raw.githubusercontent.com](https://raw.githubusercontent.com/emirhaninan/shannon-capacity-c7/main/c7/certificate.txt))

There were several advances after the May 8 review:

| Construction | Lower bound on \(\Theta(C_7)\) |
|---|---:|
| Itty–Rosin–Carstensen–Reichman, Theorem 1, using an LLM-assisted construction | \(134753^{1/10}>3.258020\). ([arxiv.org](https://arxiv.org/abs/2607.21517)) |
| Gao, Theorem 1, using recursive products | \(3.258789153908\ldots\). ([arxiv.org](https://arxiv.org/abs/2607.27869)) |
| Buys–Polak–Zuiddam | \(3.258805369885\ldots\) in the preprint; **\(3.258827985920007\)** in the updated Lean repository. ([arxiv.org](https://arxiv.org/abs/2607.29681)) |
| Tandon, Theorem 2; then Stavriianov’s different choice of inputs | \(3.258832620353\ldots\), then \(3.258834362237\ldots\). ([arxiv.org](https://arxiv.org/html/2608.30273v1)) |
| Tang; then Röhrig, both in dimension 680 | \(3.258838705444\ldots\), then \(3.258839160955\ldots\). ([raw.githubusercontent.com](https://raw.githubusercontent.com/gomyway/c9-shannon-c7-lower-bound-certificate/main/README.md)) |
| Inan, using three gadgets of dimensions \(40,80,55\), followed by a four-block terminal code | \(3.2588405876641976\ldots\). The archive supplies the exact integer and two implementations. ([github.com](https://github.com/emirhaninan/shannon-capacity-c7)) |

There is also a finite-power upper-bound advance, distinct from a capacity upper bound: O’Neill–Kirkby–Astra–Fable, Theorem 1 and Corollary 2, give \(\alpha(C_7^{\boxtimes4})\le112\) and \(\alpha(C_7^{\boxtimes5})\le392\). I also checked the OpenAI mathematics manuscript index; I did not find a resolution there. ([charlesponeill.com](https://charlesponeill.com/maths-releases/seven-cycle-five/seven-cycle-five.pdf))

## Phase 2 — A strict improvement from an overlap in the terminal construction

Write \(\alpha_k=\alpha(C_7^{\boxtimes k})\). My finite result is
\[
\boxed{\alpha_{350}\ge\sqrt M,\qquad \alpha_{700}\ge M+4.} \tag{1}
\]
The \(+4\) is a conservative bound that can be stated using \(M\) alone. The construction gives a larger, parameter-dependent integer in (3), and an asymptotic bound in (4).

The key is that two families in Inan’s last gadget **share an entire Cartesian product**. Every word in that product is distinguishable from every other word used by the gadget. Once the positions carrying such words are known, the remaining positions can be paired with one another; they need not respect the pairing in the original terminal code.

### 1. The prior cardinality is a square

Let \(G=C_7^{\boxtimes175}\). Use Inan’s three inputs to the Buys–Polak–Zuiddam rule \(S_{3b}\), and denote the resulting families in \(G\) by \(B,N,A,D,O,H,V\). Write \(U\perp W\) if no vertex of \(U\) is equal or adjacent to a vertex of \(W\). The facts needed are:
* all seven families are independent, and \(O=\varnothing\);
* \(N,A,D\) are pairwise separated;
* \(B\perp H,V\), \(N\perp H,V\), \(A\perp H\), and \(D\perp V\).

Each of the three inputs has equally large \(H\) and \(V\) families. The \(H\) and \(V\) rows of \(S_{3b}\) therefore also have equal output sizes: their four terms agree in size term by term. These properties follow from the published separation rules, the actual substitution table, and Inan’s choice of inputs. ([arxiv.org](https://arxiv.org/html/2608.30273v1))

Set
\[
 b=|B|,\qquad p=|H|=|V|,\qquad s=|N|+|A|+|D|,
 \qquad L=b+p,\qquad J=b^2+2ps.
\]
There is a one-block code of size \(L\), namely \(B\cup H\). There is a two-block code of size \(J\): take the union of the seven rectangles
\[
 BB,\quad HN,\quad HD,\quad VA,\quad NV,\quad DV,\quad AH, \tag{2}
\]
where juxtaposition means Cartesian product. To verify independence, \(BB\) is separated from every other rectangle by its endpoint coordinate \(H\) or \(V\). Within \(HN,HD,VA\), the second labels are pairwise separated; within \(NV,DV,AH\), the first labels are pairwise separated. Across the two groups, a comparison involving \(N\) separates at that coordinate. The remaining four comparisons separate by \(A\perp H\) or \(D\perp V\). Thus the sizes add. The seven rectangles can also be read off as the \(B\) and \(H\) rows of the existing binary rule \(S_{2a}\); I am not claiming that binary rule as new. ([arxiv.org](https://arxiv.org/html/2608.30273v1))

Now inspect the 49 words of the published terminal code \(K_{4a}\). **For counting only**, replace both \(H\) and \(V\) by a symbol \(P\) of weight \(p\). Read positions in the pairs \((1,4)\) and \((2,3)\). The resulting list contains, exactly once, every element of \(\mathcal T\times\mathcal T\), where
\[
 \mathcal T=\{BB,PN,PA,PD,NP,AP,DP\}.
\]
This is a finite table identity, not an assertion that \(H\) and \(V\) can be identified in a code. The sum of the weights in \(\mathcal T\) is \(J\). It follows that Inan’s reported cardinality is **\(M=J^2\)**. Equation (2) consequently attains the prior rate at length 350. ([raw.githubusercontent.com](https://raw.githubusercontent.com/spectra-research/shannon-capacity-lean/main/ShannonBounds/TerminalCodes.lean))

### 2. Remove a common rectangle and pair the remaining positions

Use subscripts \(1,2,3\) for the inputs to \(S_{3b}\). The literal input word \(AHN\) occurs in **both** its \(B\) row and its \(N\) row. Hence
\[
 E=A_1\times H_2\times N_3\ \subseteq B\cap N,\qquad
 e=|A_1|\,|H_2|\,|N_3|>0.
\]
The three counts are positive for Inan’s inputs; they are also directly accessible in the checker below. The overlap is a statement about the sets of actual words, not just their cardinalities. ([raw.githubusercontent.com](https://raw.githubusercontent.com/spectra-research/shannon-capacity-lean/main/ShannonBounds/Substitutions.lean))

Every vertex of \(E\) is isolated **in the subgraph induced by the union of the output families**. Indeed, membership in \(B\) separates it from the other vertices of \(B\) and from \(H,V\); membership in \(N\) separates it from the other vertices of \(N\) and from \(A,D\). This does not assert isolation in the ambient strong power.

Delete \(E\) from the alphabet used in (2). The residual one- and two-block constructions have respective sizes
\[
 l=L-e,\qquad Q=(b-e)^2+2p(s-e)=J-2eL+e^2.
\]
In particular,
\[
 Q-l^2=J-L^2.
\]

Consider four blocks. Choose the positions occupied by symbols of \(E\), and choose those symbols arbitrarily. In the remaining positions use as many residual two-block codes as possible, and one residual one-block code if necessary. Different choices of positions, or of an \(E\)-symbol at a marked position, give separated codes by isolation. For the same choices, independence follows from the product construction. The total size is
\[
 e^4+4e^3l+6e^2Q+4elQ+Q^2
   =J^2+4e^2(J-L^2).
\]
Alternatively we can use four copies of \(B\cup H\). Thus the exact finite bound is
\[
 \boxed{\alpha_{700}\ \ge\
 W:=\max\{L^4,\ M+4e^2(J-L^2)\}.} \tag{3}
\]

**Why the improvement is strict.** The certificate integer has \(M\equiv12\pmod{13}\). It cannot be a fourth power: the cube of a nonzero fourth power modulo 13 is \(1\), whereas \(12^3\equiv-1\). Since \(M=J^2\), this excludes \(J=L^2\). If \(J>L^2\), the second term in (3) gains at least \(4\); if \(J<L^2\), the first term gains at least \(2J+1\). This proves (1) without relying on a difference of rounded capacity estimates. ([raw.githubusercontent.com](https://raw.githubusercontent.com/emirhaninan/shannon-capacity-c7/main/c7/certificate.txt))

### 3. The asymptotic version

In an even number \(t\) of blocks, allow every pattern with an even number \(k\) of residual positions. Pair those \(k\) positions in their order of occurrence. The same separation argument gives at least
\[
 \sum_{k\ \mathrm{even}}\binom tk e^{\,t-k}Q^{k/2}
 =\frac{(e+\sqrt Q)^t+(e-\sqrt Q)^t}{2}
 \ \ge\ \frac{(e+\sqrt Q)^t}{2}
\]
words. Therefore
\[
 \boxed{\displaystyle
 \Theta(C_7)\ \ge\
 \bigl(\max\{L,\ e+\sqrt{J-2eL+e^2}\}\bigr)^{1/175}
 \ >\ M^{1/700}.} \tag{4}
\]
For the last inequality, if \(L>\sqrt J\), use \(L\). Otherwise \(L<\sqrt J\), and
\[
 Q-(\sqrt J-e)^2=2e(\sqrt J-L)>0.
\]
This proves strictness for the exact algebraic numbers.

**Reproduction.** In Inan’s `independent_check/check_c7.py`, the function `evaluate` has variables `ps`, `top`, `M`, and `d` immediately before `return M, d`. The following addition for the dimension-700 call with `exchanges.txt` computes (3) in integers. `iroot` is the upstream checker’s decimal-truncation routine. The proof above does not depend on the precision used for display. ([raw.githubusercontent.com](https://raw.githubusercontent.com/emirhaninan/shannon-capacity-c7/main/independent_check/check_c7.py))

```python
if d == 700 and fnJ == 'exchanges.txt':
    w1, w2, w3 = [Phi(profile) for profile, _ in ps]
    b, n, a, delta, o, h, v = top
    e = w1[2] * w2[5] * w3[1]       # A_1 x H_2 x N_3
    assert o == 0 and h == v and 0 < e <= min(b, n)

    s = n + a + delta
    L = b + h
    J = b*b + 2*h*s
    assert J*J == M and M % 13 == 12

    Q = (b-e)**2 + 2*h*(s-e)
    W = max(L**4, M + 4*e*e*(J-L*L))
    assert W >= M + 4
    print("length-350 size:", J)
    print("length-700 size:", W)
    print("length-700 root, truncated:", iroot(W, 700))
```

The new step is retaining the shared rectangle as a set of distinguishable symbols and pairing the other positions **after** their locations are chosen. It improves the lower bound; it gives no converse approaching Lovász’s upper bound, so the exact capacity remains open.