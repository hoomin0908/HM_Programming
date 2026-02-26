arr = [[0]*10 for _ in range(3)]
for i in range(3):
    lst = list(input().split())
    for j in range(len(lst)):
        arr[i][:len(lst)] = lst[j]

for i in range(3):
    for j in range(10):
        if arr[i][j] == 0:
            print(arr[i][j-1],end="")
            break