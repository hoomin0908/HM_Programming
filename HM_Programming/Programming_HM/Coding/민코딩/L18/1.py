id = [[65000, 35, 42, 70],
    [70, 35, 65000, 1300],
    [65000, 30000, 38, 42]]

bucket = [0]*65535

Max = -1
for i in range(3):
    for j in range(4):
        bucket[id[i][j]] += 1

for i in range(len(bucket)):
    if bucket[i] > Max:
        Max = bucket[i]
        result = i

print(result)

