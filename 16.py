def pattern16(n):
    for i in range(n):
        ch=ord("A")+i
        for j in range(i+1):
            print(chr(ch), end=" ")
        print()
pattern16(4)
