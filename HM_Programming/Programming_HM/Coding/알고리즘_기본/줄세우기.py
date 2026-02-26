P = int(input())
for tc in range(1,P+1):
    input_1 = list(map(int,input().split()))
    T = input_1[0]
    arr = input_1[1:]

    cnt = 0

    for i in range(20):
        for j in range(i):
            if arr[j] > arr[i]:
                cnt+=1     

    print(f'{T} {cnt}')