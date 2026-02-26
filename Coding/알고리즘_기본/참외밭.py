K = int(input())
arr = [list(map(int,input().split())) for _ in range(6)]
print(((arr[0][1] * arr[1][1]) - (arr[3][1]*arr[4][1]))*K)