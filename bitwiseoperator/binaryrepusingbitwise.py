def bina(a):
    if a==0:
        return 0
    result=""
    while a>0:
        bit=a&1
        result=str(bit)+result
        a=a>>1
    return result
a=int(input("enter the number"))
print(bina(a))