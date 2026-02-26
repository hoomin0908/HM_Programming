alphabet = [['A', 'B', 'C'],
            ['A', 'G', 'H'],
            ['H', 'I', 'J'],
            ['K', 'A', 'B'],
            ['A', 'B', 'C']]

bucket = [0]*26

for i in range(5):
    for j in range(3):
        index = ord(alphabet[i][j])-ord('A')
        bucket[index] += 1

for i in range(1,len(bucket)):
    bucket[i] += bucket[i-1]

result = [0]*15
for i in range(5):
    for j in range(3):
        bucket[ord(alphabet[i][j])-ord('A')] -= 1
        result[bucket[ord(alphabet[i][j])-ord('A')]] = chr(ord(alphabet[i][j]))

for i in result:
    print(i,end="")