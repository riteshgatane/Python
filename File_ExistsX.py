import os 
 
def main():
    Ret = os.path.exists("Demo.txt")

    if(Ret == True):
        print("File is Present in Current Directory")

    else:
        print("Thier is No such File")

if __name__ == "__main__":
    main()