town = [['C', 'D', 'A'],
       ['B', 'M', 'Z'],
       ['Q', 'P', 'O']]

black_list = list(input())
cnt = 0
for bad in black_list:
    for i in range(3):
        for j in range(3):
            if bad == town[i][j]:
                cnt += 1
print(f'{cnt}명')