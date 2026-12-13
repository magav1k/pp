for i in range(1,5+1):
    if i == 2:
        continue

    for j in range(1,5+1):
        if j ==3:
            continue
        print(f"{i*j:3}", end=" ")
        
    print()     