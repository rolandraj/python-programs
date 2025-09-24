def Countone(a):
    if a==0:
        return 0
    result=0
    while a>0:
        bit=a&1
        result=bit+result
        a=a>>1
    return result
a=int(input("enter the number"))
print (Countone(a))