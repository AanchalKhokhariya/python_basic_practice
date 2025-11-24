with open('sample.txt','r')as fp:
    for i in range(5):
        print(fp.readline().strip())
        