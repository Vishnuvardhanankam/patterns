def pattern2(n):
    for i in range(1,n):
        for j in range(1,i):
            print(j,end="")
        print()
pattern2(7)