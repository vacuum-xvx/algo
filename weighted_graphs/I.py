n, m = map(int, input().split())
a = [[float('inf')] * n for i in range(n)]
for i in range(n):
    a[i][i] = 0

for i in range(m):
    u, v, w = map(int, input().split())
    u -= 1
    v -= 1
    a[u][v] = min(a[u][v], w)
    a[v][u] = min(a[v][u], w)

for k in range(n):
    for i in range(n):
        for j in range(n):
            a[i][j] = min(a[i][j], a[i][k] + a[k][j])

ans = 0
for i in range(1, n):
    if max(a[i]) < max(a[ans]):
        ans = i

print(ans + 1)
