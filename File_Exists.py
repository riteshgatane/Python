import os
 
def main():
    if(os.path.exists("Demo.txt")):
        print("File is PResent in Current Directory")

    else:
        print("Thier is No such File")

if __name__ == "__main__":
    main()





