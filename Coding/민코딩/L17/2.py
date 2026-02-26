arr = [5,9,4,6,1,5,8,9]
st_index, target = map(int,input().split())
cnt = 0
for i in range(st_index,8):
    if arr[i] != target:
        cnt += 1
    if arr[i] == target:
        print(cnt)
        break