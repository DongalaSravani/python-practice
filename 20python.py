x=int(input())
if x<=0:
    print("very low")
elif 0<x<=20:
    print("low")
elif 20<x<50:
    print("medium")
elif 50<x<=100:
    print("high")
else:
    print("selected invalid value ")