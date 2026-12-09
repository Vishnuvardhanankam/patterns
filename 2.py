def pattern2(n):
    for i in range(n):
        for j in range(i):
            print("*",end="")
        print()
pattern2(4)