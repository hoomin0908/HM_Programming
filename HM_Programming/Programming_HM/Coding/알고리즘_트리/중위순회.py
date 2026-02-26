for tc in range(1,11):
    N = int(input())
    arr = [list(input().split()) for _ in range(N)]
    words = ['']
    result = []
    for i in range(N):
        words.append(arr[i][1])

    #now list words = [ ,W,F,R,O,T,A,E,S]

    def in_order(num):

        if num >= len(words) or words[num] == ' ':
            return
        in_order(num*2)
        result.append(words[num])
        in_order(num*2+1)

    in_order(1)
    
    print(f'#{tc}',end=" ")
    for i in result:
        print(i,end="")
    print()