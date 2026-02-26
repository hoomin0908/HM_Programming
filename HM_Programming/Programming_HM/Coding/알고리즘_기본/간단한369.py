N = int(input())
arr = []
for i in range(1,N+1):
    arr.append(i)
for i in range(len(arr)):
    cnt = 0
    for j in str(arr[i]):
        if int(j) % 3 == 0 and int(j) != 0:
            cnt += 1
        if cnt == 1:
            arr[i] = '-'
        if cnt == 2:
            arr[i] = '--'
        if cnt == 3:
            arr[i] = '---'

print(*arr)