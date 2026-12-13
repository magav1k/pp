p=int(input())
print()
for a in range(1,p+1):

    for b in range(1,p+1):

        if 2*(a+b)==p and a<=b:

            print(f"{a} {b}")