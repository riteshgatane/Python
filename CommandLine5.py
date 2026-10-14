import sys

if(len(sys.argv) == 3):
    No1 = int(sys.argv[1])
    No2 = int(sys.argv[2])
    Ans = No1 + No2 
    print("Addtion is:",Ans)

elif(len(sys.argv) == 1):
    print("Thier is only One Argument Not able to do Opration:",sys.argv[0])

elif(len(sys.argv) == 2):
    print(f"THeir is only Two Argment:{sys.argv[0],sys.argv[1]}")

else:
    print("Invalid Number of Arguments")
