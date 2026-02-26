T = int(input())
card = list(map(int,input().split()))
arr = [0]*T

for i in range(T):
    result = i - card[i]
    for j in range(i,result,-1):
        arr[j] = arr[j-1]
    
    arr[result] = i+1

print(*arr)

