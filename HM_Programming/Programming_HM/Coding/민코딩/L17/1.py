arr = ['M','T','K','C']
n = input()

def isExist():
    for i in arr:
        global result
        result = False
        if i == n:
            result = True
            break
        else:
            continue
    return result
find = isExist()
if find :
    print('발견')
else:
    print('미발견')