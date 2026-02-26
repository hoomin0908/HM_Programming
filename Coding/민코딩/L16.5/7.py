cnt = 1
arr = [[0]*4 for _ in range(7)]
for i in range(7):
    for j in range(4):
        arr[i][j] = cnt
        cnt += 1
a,b,c = map(int,input().split())

for i in range(7):
    if i == a or i == b or i == c:
        arr[i] = [0]*4

for i in arr:
    print(*i)
print()