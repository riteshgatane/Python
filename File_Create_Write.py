def main():
    try :
        fobj = open("Demo.txt" ,"w" )  #In open we Create and read the file
        
        print("File Gets Opened")

        fobj.write("Jay Ganesh...")

        fobj.close()
    
    except FileNotFoundError as fobj:
        print("File is Not present in Cureent Directory")

if __name__ == "__main__":
    main()