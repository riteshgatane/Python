
def Average(Value1 ,Value2 ,Value3):
    Average = (Value1 + Value2 + Value3) / 3
    return Average

def main():
    No1 = int(input("Enter the First Number:"))
    No2 = int(input("Enter the Second Number:"))
    No3 = int(input("Enter the Third Number:"))

    Ret = Average(No1,No2,No3)
    print("Average of Three Number is:",Ret)



if __name__ == "__main__":
    main()