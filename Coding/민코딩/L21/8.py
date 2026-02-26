n = int(input())
y,x = 5,5
for i in range(n):
    ll = input()
    def mouse(command):
            global y,x
            if command == 'up':
                y-=1
            elif command == 'down':
                y+=1
            elif command == 'left':
                x-=1
            elif command == 'right':
                x+=1
            elif command == 'click':
                print(f'{y},{x}')
    mouse(ll)