def main():
    try :
        fobj = open("Demo.txt" ,"a" ) 
        
        print("File Gets Opened")

        fobj.write(" Pune Maharastra")

        fobj.close()
    
    except FileNotFoundError as fobj:
        print("File is Not present in Cureent Directory")

if __name__ == "__main__":
    main()