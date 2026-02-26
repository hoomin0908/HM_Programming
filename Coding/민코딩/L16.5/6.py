arr = list(input())

def maxindex():
    Max = -21e8
    for i in range(len(arr)):
        if ord(arr[i]) > Max:
            Max = ord(arr[i])
            maxi = i   
    print(maxi)

maxindex()

def minindex():
    Min = 21e8
    for i in range(len(arr)):
        if ord(arr[i]) < Min:
            Min = ord(arr[i])
            mini = i    
    print(mini)

minindex()