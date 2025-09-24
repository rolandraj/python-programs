
def check_powerof_two(num):
    if num==0:
        return 0
    if num&(num-1)==0:
        return "power of 2"
    else:
        return "not the power of 2"
num=int(input("enyter the number"))
print(check_powerof_two(num))