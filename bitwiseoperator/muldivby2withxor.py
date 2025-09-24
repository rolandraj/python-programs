"""Implement multiplication by 2 and division by 2 using bitwise shift operators."""
def muldivbitwise(num,operation):
    if operation=="mul":
        return num<<1
    elif operation=="div":
        return num>>1
num=int(input("enter the number : "))
option=input("enter mul or div : ")
print(muldivbitwise(num,option))