arr = [list(input()) for _ in range(3)]
Max = -21e8
for i in range(3):
    if len(arr[i])>Max:
        Max = len(arr[i])
        MAX = i
arr[MAX],arr[0] = arr[0],arr[MAX]

for i in arr:
    for j in i:
        print(j,end="")
    print()