def main():
    try :
        open("Demo.txt" ,"r" )
        print("File Gets Opened")
    
    except FileNotFoundError as fobj:
        print("File is Not present in Cureent Directory")

if __name__ == "__main__":
    main()