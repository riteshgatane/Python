def main():
    try :
        fobj = open("Demo.txt" ,"w" ) 
        
        print("File Gets Opened")

        fobj.write("Marvellous Infosystems")

        fobj.close()
    
    except FileNotFoundError as fobj:
        print("File is Not present in Cureent Directory")

if __name__ == "__main__":
    main()