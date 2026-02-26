n = int(input())
k = int(input())

def abc(level):
    if level == n:
        return
    for _ in range(k):
        abc(level+1)
abc(0)