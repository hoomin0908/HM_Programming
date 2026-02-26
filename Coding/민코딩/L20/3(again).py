n = list(map(int,input().split()))
def mj_move(step,index):

    if index == len(step):
        return
    
    print(step[index],end=" ")
    if index < len(step)-1:
        mj_move(step,index+1)
        print(step[index],end=" ")
        
mj_move(n,0)