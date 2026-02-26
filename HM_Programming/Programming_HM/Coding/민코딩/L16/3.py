arr = list(input())
n = int(input())

new = arr[:n] + ['A'] + arr[n:]

for i in range(len(new)):
    print(new[i],end="") 