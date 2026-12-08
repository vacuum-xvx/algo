import heapq

n = int(input())
c = list(map(int, input().split()))
m = int(input())
a = [[] for i in range(n)]

for i in range(m):
    u, v = map(int, input().split())
    u -= 1
    v -= 1
    a[u].append((v, c[u]))
    a[v].append((u, c[v]))

d = [float('inf')] * n
d[0] = 0
q = [(0, 0)]

while q:
    x, u = heapq.heappop(q)
    if x != d[u]:
        continue

    for v, w in a[u]:
        if x + w < d[v]:
            d[v] = x + w
            heapq.heappush(q, (d[v], v))

print(-1 if d[n-1] == float('inf') else d[n-1])
