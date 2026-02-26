S = list(input())
bucket = [0]*26
Max = -21e8
for i in range(len(S)):
    bucket[ord(S[i])-ord('A')]+=1
for i in range(len(bucket)):
    if bucket[i] > Max:
        Max = bucket[i]
        result = chr(i+ord('A'))
print(result)