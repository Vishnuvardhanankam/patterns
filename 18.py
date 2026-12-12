def pattern18(n):
    for i in range(1,n+1):
        for ch in range(ord("F")-i,ord("F")):
            print(chr(ch),end="")
        print()
pattern18(5)