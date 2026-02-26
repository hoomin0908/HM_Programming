from collections import deque

N = int(input())
arr = [list(map(int,input())) for _ in range(N)]
used = [[0]*N for _ in range(N)]

dyc = [0,0,1,-1]
dxc = [1,-1,0,0]

q= deque()
while q:
    for i in range(N):
        for
    rdy,rdx = q.popleft()
    
    for d in range(4):
        dy = i + dyc[d]
        dx = j + dxc[d]
        if dy < 0 or dx < 0 or dy< N-1 or dx< N-1 : continue
        if arr[dy][dx] == 1:
            a,b = dy,dx
            q.append(a,b)
                