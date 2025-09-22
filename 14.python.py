num=list(map(int,input().split()))
for i in num:
    if i>0:
        print("positive",i)
    elif i<0:
        print("negative",i)
    else:
        print("zero")
    