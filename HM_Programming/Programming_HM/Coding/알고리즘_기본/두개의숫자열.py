T = int(input())
for tc in range(1,T+1):
    N,M = map(int,input().split())
    Ai = list(map(int,input().split()))
    Bj = list(map(int,input().split()))

    Max = -21e8

    if N < M:
        for i in range(M-N+1):
            result = 0
            for j in range(N): 
                result += Ai[j]*Bj[j+i]
            if result > Max:
                Max = result
    if N > M:
        for i in range(N-M+1): 
            result = 0
            for j in range(M): 
                result += Bj[j]*Ai[j+i]
            if result > Max:
                Max = result
    
    print(f'#{tc} {Max}')
