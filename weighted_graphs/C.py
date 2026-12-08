import heapq

n, s, f = map(int, input().split())
a = [list(map(int, input().split())) for i in range(n)]
s -= 1
f -= 1

d = [float('inf')] * n
p = [-1] * n
d[s] = 0
q = [(0, s)]

while q:
    x, u = heapq.heappop(q)
    if x != d[u]:
        continue

    for v, w in enumerate(a[u]):
        if w == -1:
            continue
        if x + w < d[v]:
            d[v] = x + w
            p[v] = u
            heapq.heappush(q, (d[v], v))

if d[f] == float('inf'):
    print(-1)
else:
    ans = []
    while f != -1:
        ans.append(f + 1)
        f = p[f]
    ans.reverse()
    print(*ans)
