arr = [[3,5,4],
       [1,1,2],
       [1,3,9]]

y,x = map(int,input().split())

dy = [0,0,1,-1]
dx = [1,-1,0,0]

Sum = 0
for d in range(4):
    dyc = dy[d] + y
    dxc = dx[d] + x
    if dyc <0 or dxc<0 or dyc > 2 or dxc>2:continue
    Sum += arr[dyc][dxc]

print(Sum)