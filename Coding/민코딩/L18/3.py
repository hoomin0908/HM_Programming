arr = [[1, 3, 3, 5, 1],
       [3, 6, 2, 4, 2],
       [1, 9, 2, 6, 5]]
n = int(input())
bucket = [0]*15
result = []
for i in range(3):
    for j in range(5):
       bucket[arr[i][j]] += 1
for i in range(1,15):
    if bucket[i] == n:
       result.append(i)
result = sorted(result)
for i in range(len(result)):
    print(result[i],end=" ")