n = list(input())
def abc(lst,index):

    if index == 5:
        print()
        return
    
    if index < 5 :
        print(lst[index],end="")
        abc(lst,index+1)
        print(lst[index],end="")
    
abc(n,0)