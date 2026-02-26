N = int(input())
arr = [[0]*1001 for _ in range(1001)]
Sum = 0
for num in range(1,N+1):
    y,x,a,b = map(int,input().split())
    dy = y + a
    dx = x + b  
    for i in range(y,dy):
        for j in range(x,dx):
            arr[i][j] = num

for d in range(1,N+1):
    cnt = 0
    for i in range(1001):
        for j in range(1001):
            if arr[i][j] == d:
                cnt += 1
    print(cnt)