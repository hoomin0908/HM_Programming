vect = [[3,7,4],
        [2,2,4],
        [2,2,5]]
target = list(map(int,input().split()))
Max = -21e8

for i in target:
    cnt = 0
    for j in vect:
        for d in j:
            if i == d:
                cnt += 1
    if cnt > Max:
        Max = cnt
        Maxi = i
print(Maxi)