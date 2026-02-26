branch,n = map(int,input().split())
cnt = 0
def abc(level):
    global cnt
    cnt+=1
    if level == n:
        return
    
    for _ in range(branch):
        abc(level+1)

abc(0)
print(cnt)
