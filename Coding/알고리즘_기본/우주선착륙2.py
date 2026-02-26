T = int(input())
for tc in range(1,T+1):
    N,M = map(int,input().split())
    arr = [list(map(int,input().split()))for _ in range(N)]

    dys = [0,0,1,-1,-1,1,-1,1]
    dxs = [1,-1,0,0,-1,1,1,-1]

    final = 0

    for i in range(N):
        for j in range(M):
            cnt = 0
            for d in range(8):
                dy = dys[d] + i
                dx = dxs[d] + j
                if dy < 0 or dx < 0 or dy > N-1 or dx > M-1:
                    continue
                if arr[dy][dx] < arr[i][j]:
                    cnt += 1
            if cnt >= 4:
                final += 1
    
    print(f'#{tc} {final}')