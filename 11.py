def pattern11(n):
    k=1
    for i in range(1,n):
        if i%2==0:
            k=0
        else:
            k=1
        for j in range(i):
            print(k," ",end="")
            k=1-k
        print()
pattern11(6)