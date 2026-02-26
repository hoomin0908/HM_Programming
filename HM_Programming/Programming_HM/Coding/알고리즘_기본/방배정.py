N,K = map(int,input().split())
room = [[0]*2 for _ in range(6)]
for _ in range(N):
    S,Y = map(int,input().split())

    for i in range(1,7):
        for j in range(2):
            if S == j and Y == i:
                room[i-1][j] += 1

for i in range(6):
    for j in range(2):
        if 0< room[i][j] <= K:
            room[i][j] = 1
        if room[i][j] > K:
            room[i][j] = (room[i][j]+K-1)//K
Sum = 0
for i in room:
    for j in i :
        Sum += j
    
print(Sum)
