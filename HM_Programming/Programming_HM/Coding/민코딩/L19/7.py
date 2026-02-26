vect = [[0]*3 for _ in range(4)]
for _ in range(4):
    y,x = map(int,input().split())
    vect[y][x]=5
for i in range(4):
    for j in range(3):
        print(vect[i][j],end=" ")
    print()