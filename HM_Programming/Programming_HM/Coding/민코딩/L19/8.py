image= [list(map(int,input().split())) for _ in range(4)]
blocky = [0,1]
blockx = [0,1,2]

Max = -1
for i in range(3):
    for j in range(2):
        Sum = 0
        for d in range(2):
            for m in range(3):
                dy = blocky[d]+i
                dx = blockx[m]+j
                Sum = image[dy][dx]
        if Sum > Max:
            Max = Sum
            Maxi = i
            Maxj = j
print(f'({Maxi},{Maxj})')
