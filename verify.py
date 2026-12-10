from itertools import product
from functools import cache


@cache
def gap(t):
    return int(t == 0) + sum(gap(t-j) for j in range(2, t+1))


def formula(n, k):
    if n < 3:
        return (k+1)*(1 if n == 1 else 4)
    a = 2*n-4
    empty = a*a+4*a*(k+1)+2*(k+1)**2+2

    def w(j):
        return n+k+j-1 if j else 1

    return empty + 2*sum(w(i)*w(j)*gap(n-3-i-j)
                         for i in range(n-2) for j in range(n-2-i))


def direct(n, k):
    rows = list(product((0, 1), repeat=n))

    def good(u, v):
        return all((a*a+b*c, a*b+b*d, c*a+d*c, c*b+d*d) == (a,b,c,d)
                   for a,b,c,d in zip(u,u[1:],v,v[1:]))

    g = [[j for j,v in enumerate(rows) if good(u, v)] for u in rows]
    weights = [k**u[-1] for u in rows]
    for _ in range(n-1):
        out = [0]*len(rows)
        for i, row in enumerate(g):
            for j in row:
                out[j] += weights[i]
        weights = out
    return sum(y*k**u[0] for u,y in zip(rows,weights))


if __name__ == '__main__':
    rows = [(0,1,1),(0,4,4),(2,12,18),(2,24,52),(4,52,140),(6,96,326),
            (10,180,726),(16,324,1518),(26,580,3072),(42,1024,6030),
            (68,1796,11594),(110,3128,21912)]
    for k in [1,2,3,7,21]:
        a = [0] + [formula(n,k) for n in range(1,45)]
        for n,(p,q,r) in enumerate(rows, 1):
            assert a[n] == (p*k+q)*k+r
        for n in range(2,8):
            assert a[n] == direct(n,k)
        for n in range(11,len(a)):
            assert sum(c*a[n-j] for j,c in enumerate([1,-6,12,-5,-12,12,3,-6,0,1])) == 0
    print('A224665 OK')
