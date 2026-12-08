import sys
import heapq
from array import array

it = (int(x) for line in sys.stdin.buffer for x in line.split())
num = next(it)

for i in range(num):
    n, m = next(it), next(it)
    head = array('i', [-1]) * n
    to = array('i')
    w = array('i')
    nx = array('i')

    for j in range(m):
        a, b, c = next(it), next(it), next(it)
        nx.append(head[a])
        head[a] = len(to)
        to.append(b)
        w.append(c)

        nx.append(head[b])
        head[b] = len(to)
        to.append(a)
        w.append(c)

    s = next(it)
    d = [2009000999] * n
    d[s] = 0
    q = [(0, s)]

    while q:
        x, u = heapq.heappop(q)
        if x != d[u]:
            continue

        e = head[u]
        while e != -1:
            v = to[e]
            if x + w[e] < d[v]:
                d[v] = x + w[e]
                heapq.heappush(q, (d[v], v))
            e = nx[e]

    sys.stdout.write(' '.join(map(str, d)) + '\n')
    del head, to, w, nx, d, q
