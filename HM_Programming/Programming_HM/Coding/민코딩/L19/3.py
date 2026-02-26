arr=[['_','_','_','_','_'],
     ['_','_','_','_','_'],
     ['_','_','_','_','_'],
     ['_','_','_','_','_']]
for _ in range(2):
    y,x = map(int,input().split())

    dyc= [0,0,1,-1,-1,-1,1,1]
    dxc= [1,-1,0,0,1,-1,1,-1]

    for d in range(8):
        dy = dyc[d]+y
        dx = dxc[d]+x
        if dy<0 or dx<0 or dy>3 or dx>4:
            continue
        arr[dy][dx] = '#'

for i in arr:
    for j in i:
        print(j,end=" ")
    print()