alph = ord('A')
arr = [[0]*3 for _ in range(6)]
a,b = map(int,input().split())

for j in range(2,-1,-1):
    for i in range(5,-1,-1):
        arr[i][j] = alph
        alph += 1
print(chr(arr[a][b]))