import heapq

n = int(input())
s, f = map(int, input().split())
r = int(input())
a = [[] for i in range(n+1)]

for i in range(r):
    u, t, v, t2 = map(int, input().split())
    a[u].append((t, v, t2))

for row in a:
    row.sort()

d = [float('inf')] * (n+1)
d[s] = 0
q = [(0, s)]

while q:
    x, u = heapq.heappop(q)
    if x != d[u]:
        continue

    while a[u] and a[u][-1][0] >= x:
        t, v, t2 = a[u].pop()
        if t2 < d[v]:
            d[v] = t2
            heapq.heappush(q, (t2, v))

print(-1 if d[f] == float('inf') else d[f])
