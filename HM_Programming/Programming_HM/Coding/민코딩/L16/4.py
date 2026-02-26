a = list(map(int,input().split()))
b = list(map(int,input().split()))
result = []
for i in range(4):
    result.append(a[i]+b[3-i])

print(*result)