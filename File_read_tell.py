def main():
    try :
        fobj = open("Demo.txt" ,"r" ) 
        
        print("File Gets Opened")

        print("file offset is: ",fobj.tell())

        Data  = fobj.read(10)
        print(Data)

        print("file offset is: ",fobj.tell())

        fobj.close()
    
    except FileNotFoundError as fobj:
        print("File is Not present in Cureent Directory")

if __name__ == "__main__":
    main()