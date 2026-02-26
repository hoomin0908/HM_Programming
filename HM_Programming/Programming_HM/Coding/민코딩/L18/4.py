arr = list(input())
bucket=[0]*len(arr)
for i in range(len(arr)):
    bucket[ord(arr[i])-ord('A')] += 1
cnt = 0
for i in range(len(arr)):
    if bucket[i]>=1:
        cnt+=1
print(f'{cnt}개')