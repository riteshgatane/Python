def Addition(No1 ,No2):
    Add = No1 + No2 
    return Add

def Subtraction(No1 ,No2):
    if No1 > 0:
        Sub = No1 - No2
        return Sub

def Multiplication(No1 ,No2):
    Multi = No1 * No2
    return Multi

def Division(No1 , No2):
     Divi = No1 / No2
     return Divi 

def Remainder(No1 , No2):
    Remain = No1%No2
    return Remain


def main():
    print("Enter the First Number:")
    Value1 = (int)(input())

    print("Enter the Second Number:")
    Value2 = (int)(input())

    Ret = Addition(Value1 ,Value2)
    sRet = Subtraction(Value1 ,Value2)
    mRet = Multiplication(Value1 ,Value2)
    dRet = Multiplication(Value1 ,Value2)
    rRet = Remainder(Value1 ,Value2)

    print("Addition is :",Ret)
    print("Subtraction  is :",sRet)
    print("Multiplication is :",mRet)
    print("Division is :",dRet)
    print("Remainder is :",rRet)



if __name__ == "__main__":
    main()