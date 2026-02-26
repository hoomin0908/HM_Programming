vect = ['B','T','K','I','G','Z']
alp = list(input().split())
cnt = 0
for i in alp:
    for j in vect:
        if i == j:
            cnt += 1
print(cnt)