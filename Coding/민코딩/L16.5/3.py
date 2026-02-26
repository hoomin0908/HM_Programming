a = list(map(int,input().split()))
arr = [[0]*3 for _ in range(2)]
arr[0] = a[:3]
arr[1] = a[3:]

Max = -21e8
Min = 21e8

for i in range(2):
    for j in range(3):
        if arr[i][j] > Max:
            Max = arr[i][j]
            maxi = i
            maxj = j
        if arr[i][j] < Min:
            Min = arr[i][j]
            mini = i
            minj = j

print(f'({maxi},{maxj})')
print(f'({mini},{minj})')