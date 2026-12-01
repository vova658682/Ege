for p in range(int(max('R4T3NK4'),36)+1,37):
    for s in range(int(max('BO'),36)+1 - 2,35):
        num_1 = int('R4',p-1)
        num_2 = int('B0',s+2)
        num_3 = int('T3NK4',p)
        if num_1 + num_2 + num_3 == 23593399:
            print(p*s)

