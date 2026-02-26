arr = [[3,5,9],
       [4,2,1],
       [5,1,5]]

a,b,c = map(int,input().split())

def isExist(x):
    for i in range(3):
        for j in range(3):
            if arr[i][j] == x:
                return True
    return False
for i in (a,b,c):
    if isExist(i):
        print(f'{i}:존재')
    else :
        print(f'{i}:미발견')
