n = int(input())
def bbq(level):
    print(level,end=' ')
    if level == 0:
        return
    bbq(level-1)
    print(level,end=" ")

bbq(n)