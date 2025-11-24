for i in range(1,21):
    if i>1:
        flag = 0
        for j in range(2,int(i**0.5)+1):
            if i%j == 0:
                flag = 1
                break
        if flag==0:
            print(i)