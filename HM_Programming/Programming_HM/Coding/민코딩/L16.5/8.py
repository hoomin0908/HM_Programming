arr = [['A','7','9','T','K','Q'],
       ['M','I','N','C','O','D']]
a,b = input().split()
def isExist():
    global cnta, cntb
    cnta = 0
    cntb = 0
    for i in range(2):
        for j in range(6):
            if arr[i][j] == a :
                cnta += 1
            else :
                continue
            if arr[i][j] == b:
                cntb += 1
            else :
                continue
    if cnta > 0:
        print(f'{a} : 존재')
    if cnta == 0:
        print(f'{a} : 없음')
    if cntb > 0:
        print(f'{b} : 존재')
    if cntb == 0:
        print(f'{b} : 없음')

isExist()
                