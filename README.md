# Square arrays with idempotent adjacent blocks

Yusuke Saito · 10 December 2026 · AI-assisted with OpenAI Codex · Unrefereed research note

[OEIS A224665](https://oeis.org/A224665) · [Paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Verification program](verify.py) · [Collection](https://github.com/retortpasta/integer-sequence-proofs)

**日本語要約**　隣接する2×2部分行列がすべて冪等な正方行列を分類し、任意の正の要素上限で9次漸化式を証明。

Let $T(n,k)$ count $n$ by $n$ arrays with entries in $\{0,\ldots,k\}$ for which every consecutive two-by-two block is idempotent under ordinary multiplication. R. H. Hardin's [OEIS A224665](https://oeis.org/A224665) (14 April 2013) records empirical row formulas and a common column recurrence for $1\le k\le7$.

## Theorem

For every $k\ge1$ the series $\sum_{n\ge1}T(n,k)z^n$ has denominator dividing

$$
D(z)=(1-z)^3(1-z-z^2)^3
$$

with numerator degree at most 10 over this denominator. This proves the recorded recurrence from $n=11$ for all alphabet bounds. We also give an exact polynomial of degree at most two in $k$ for every size.

## Structure

For a block with rows $(a,b),(c,d)$ idempotence is equivalent to

$$
a,d\in\{0,1\},\qquad bc=0,\qquad b+c>0\ \Longrightarrow\ a+d=1.
$$

Indeed the diagonal equations give $bc=a(1-a)=d(1-d)$ and all entries are nonnegative integers. The remaining equations are the displayed implication. For $n\ge2$ only the northeast and southwest corners may exceed one. Each positive choice at either corner has weight $k$. All other entries have binary values.

The first counts are $T(1,k)=k+1$ and $T(2,k)=4+4k$. Assume $n\ge3$. An interior 1 has precisely one of its west and south neighbours positive, and precisely one of its north and east neighbours positive. West and north cannot both be positive, nor can south and east, by the forbidden opposite-corner pair $bc$. Hence both horizontal neighbours or both vertical neighbours are positive. Iteration extends this line to the boundary. Lines in different orientations cannot cross and parallel lines cannot be adjacent.

## Counting the boundary

With a zero interior, the top and left sides, omitting the two weighted corners, consist of prefixes of ones from the northwest corner. For instance a 1 at an internal position of the top side forces a 1 to its west since the cell below it is zero. The two prefix lengths are either both zero, or positive and at most $n-1$ with minimum one. The latter restriction is exactly the forbidden opposite pair at the corner. The southeast side pair obeys the rotated rule.

Of the $2n-2$ northwest choices, $A=2n-4$ reach neither weighted corner's immediate neighbour and one choice reaches each of the two. The northeast corner can be positive precisely when exactly one of its two neighbours is positive, and similarly for the southwest. Summing the independent corner choices yields

$$
E(n,k)=A^2+4A(1+k)+2(1+k)^2+2.
$$

Indeed the last two terms distinguish the two ways to reach different corners from the two ways to reach the same corner.

Suppose there are horizontal interior lines. Their row indices form a nonempty subset of $2,\ldots,n-1$ with successive gaps at least two. Every remaining interior cell is zero. The left boundary immediately above and below each full row must be zero by the block rule. At any other unfilled interior row a 1 in the left column forces a 1 above. The corresponding right column forces propagation downwards. Thus the only additional choices are at the northwest and southeast ends.

If the first line is at row $a+2$, the northwest choices have weight

$$
w_n(a)=
\begin{cases}
1 & a=0,\\
n+k+a-1 & a\ge1.
\end{cases}
$$

For $a=0$ the top must vanish. Otherwise there is one empty choice. With left prefix length one the top prefix can have length 1 through $n-1$, with one additional weighted extension of the length $n-1$ choice. With left prefix length 2 through $a$ the top prefix must have length one. These account for the displayed weight. Rotation gives $w_n(b)$ at the opposite end, where the last line is at row $n-1-b$. All these configurations satisfy the local rule: along a full line the neighbouring row is zero, while away from the lines the only nonzeros are the prefixes just counted.

Write $t$ for the distance between the first and last full lines. The intermediate gaps are a composition of $t$ into parts at least two, including the empty composition for $t=0$. Thus

$$
G(z)=\sum_{t\ge0}g_tz^t=\frac{1-z}{1-z-z^2},\qquad
T(n,k)=E(n,k)+2\sum_{a+b+t=n-3}w_n(a)w_n(b)g_t.
$$

Transposition accounts for the factor two. This also proves polynomiality in $k$.

## Recurrence

With $y$ an auxiliary variable define

$$
W(y,z)=1+(y+k-1)\frac{z}{1-z}+\frac{z}{(1-z)^2},\qquad
R(y,z)=z^3G(z)W(y,z)^2.
$$

Let $R_j(z)$ denote its coefficient of $y^j$. The generating function for the line sum before doubling is $\sum_{j=0}^2(z\,d/dz)^jR_j(z)$, because the operator multiplies the coefficient of $z^n$ by $n$. At 1 the pole order of $R_j$ is at most $3-j$ and at either Fibonacci root at most one. Each differentiation increases pole orders by at most one. The zero-interior contribution is quadratic in $n$ and so introduces only a pole at 1 of order at most three.

For the starting index, at infinity $R(y,z)=(2-y-k)^2 z^2+O(z)$. The differential operator acts on the leading power by multiplication by two, so the doubled line part has leading term $2k^2 z^2$. Summing $E(n,k)$ from $n=0$ gives a proper rational function, since it is generated by applying a polynomial in $z\,d/dz$ to $1/(1-z)$. Starting at three subtracts the initial polynomial through degree two. The total quadratic coefficient at infinity is therefore

$$
2k^2-E(2,k)+T(2,k)=0.
$$

Here $E(2,k)$ means polynomial extrapolation only. The total function grows at most linearly at infinity, proving the degree bound with $\deg D=9$.

## Verification and context

Run `python3 -I -B verify.py`. It compares the formula to direct binary-support enumeration with weights, checks the twelve empirical row polynomials and tests the recurrence independently. On 10 December 2026, searches by table identifier and idempotent-window condition, including the issues and pull requests of [Left to Solve](https://github.com/lefttosolve2/open-math-agents), identified earlier finite-size work on [size five](https://lefttosolve.com/p/oeis-a224667) and [size six](https://lefttosolve.com/p/oeis-a224668). We found no earlier proof of the uniform recurrence in this search. Priority is unverified.
