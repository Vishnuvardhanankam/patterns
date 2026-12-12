def pattern17(n):
    for i in range(n):
        for j in range(1,n-i):
            print(" ",end="")
        ch=ord("A")
        for j in range(2*i+1):
            print(chr(ch), end="")
            br=(2*i+1)//2
            if j<br:
                ch+=1
            else:
                ch-=1
        for j in range(1,n-i):
            print(" ",end="")
        print()
pattern17(7)