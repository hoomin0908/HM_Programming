def ddakji(x):
    star, round, rec, tri = 0,0,0,0
    for i in x:
        if i == 4:
            star += 1
        if i == 3:
            round += 1
        if i == 2:
            rec += 1
        if i == 1:
            tri += 1
    return star, round, rec, tri

N = int(input())
for _ in range(N):
    a = list(map(int,input().split()))
    b = list(map(int,input().split()))
    astar, around, arec, atri = ddakji(a[1:])
    bstar, bround, brec, btri = ddakji(b[1:])
    if astar > bstar:
        print('A')
    elif astar < bstar:
        print('B')
    elif around > bround:
        print('A')
    elif around < bround:
        print('B')
    elif arec > brec:
        print('A')
    elif arec < brec:
        print('B')
    elif atri > btri:
        print('A')
    elif atri < btri:
        print('B')
    else :
        print('D')