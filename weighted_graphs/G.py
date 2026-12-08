n = int(input())
a = [list(map(int, input().split())) for i in range(n)]

for k in range(n):
    for i in range(n):
        for j in range(n):
            a[i][j] = min(a[i][j], a[i][k] + a[k][j])

flag = False
for i in range(n):
    if a[i][i] < 0:
        flag = True

if flag:
    print(-1)
else:
    ans = float('inf')
    for i in range(n):
        for j in range(n):
            if i != j:
                ans = min(ans, a[i][j])
    print(-1 if ans == float('inf') else ans)
