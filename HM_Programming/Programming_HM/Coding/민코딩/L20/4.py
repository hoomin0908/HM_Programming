def abc(level):

    if level == 6+n:
        print(level,end=" ")
        return
    
    abc(level+2)
    print(level,end=" ")

n = int(input())
abc(n)
