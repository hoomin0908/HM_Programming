arr = [list(map(int,input().split())) for _ in range(3)]

bucket = [0]*10

lst = []

for i in range(3):
    for j in range(3):
        bucket[arr[i][j]]+=1

for i in range(1,10):
    if bucket[i] == 0:
        lst.append(i)

result = sorted(lst)
for i in range(len(result)):
    print(result[i],end=" ")