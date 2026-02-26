arr = [[3,3,5,3,1],
       [2,2,4,2,6],
       [4,9,2,3,4],
       [1,1,1,1,1],
       [3,3,5,9,2]]

dyc = [-1,-1,1,1]
dxc = [1,-1,1,-1]
Max = -1
for i in range(5):
    for j in range(5):
        Sum = 0
        for d in range(4):
            dy = dyc[d]+i
            dx = dxc[d]+j
            if dy<0 or dx<0 or dy>4 or dx>4:continue
            Sum += arr[dy][dx]
        if Sum > Max:
            Max = Sum
            Maxi = i
            Maxj = j
print(Maxi,Maxj)