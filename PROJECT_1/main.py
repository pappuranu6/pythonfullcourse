'''
1 for sanke 
-1 for water 
o for gun 
'''
import random 

computer=random.choice([-1,0,1])
youstr=input("Enter the your choice :")
youDict={"s":1,"w":-1,"g":0}
reverseDict={1:"snake",-1:"water",0:"gun"}


you = youDict[youstr]

print(f"you chose{reverseDict[you]}\ncomputer chose {reverseDict[computer]}")

if(computer==you):
    print("its a drow ")

else:
    if(computer ==-1 and you ==1):
        print("you win ")
    elif(computer==-1 and you==0):
        print("you lose")
    elif(computer==-1 and you==1):
        print(" you lose")        
    elif(computer==1 and you==0):
        print("you win ")    
    elif(computer==0 and you==-1):    
        print("you win ")
    elif(computer==0 and you==1):
        print("you lose")
    else:
        print("something went rong plz try after sometime thanks for intersting ")       