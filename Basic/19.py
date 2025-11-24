for i in range(1,21):
    if i>1:
        flag = True
        for j in range(2, int(i ** 0.5)+1):
            if i%j == 0:
                flag = False
                break
        if flag:
            i = [i]
            print(int(str(i)[0::2]))