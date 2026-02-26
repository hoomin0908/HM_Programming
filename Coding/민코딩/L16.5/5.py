arr = list(input())
a = input()
b = input()

for i in range(len(arr)):
    if arr[i] == a:
        arr[i] = b
for i in arr:
    print(i,end="")