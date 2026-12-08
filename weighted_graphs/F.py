n, s, t = map(int, input().split())
a = [list(map(int, input().split())) for i in range(n)]

for i in range(n):
    for j in range(n):
        if a[i][j] == -1:
            a[i][j] = float('inf')

for k in range(n):
    for i in range(n):
        for j in range(n):
            a[i][j] = min(a[i][j], a[i][k] + a[k][j])

print(-1 if a[s-1][t-1] == float('inf') else a[s-1][t-1])
