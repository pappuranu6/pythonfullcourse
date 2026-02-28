#QUESTION NUMBER 1 . WRITE a PROGRAM TO FIND THE GREATEST NUMBER  FOUR NUMBER ENTER THE USers 
  


a1=int(input("enter the four number1:"))
a2=int(input("enter the four number2:"))
a3=int(input("enter the four number3"))
a4=int(input("enter the four number4:"))


if(a1>a2 and a1>a3 and a1>a4):
    print("greatest number id a1:",a1)

elif(a2>a1 and a2>a3 and a2>a4):
    print("greatest number id a2:",a2)

elif(a3>a1 and a3>a2 and a3>a4):
    print("greatest number id a1:",a3)

elif(a4>a2 and a4>a3 and a4>a1):
     print("greatest number id a4:",a4)



#QUESTION NUMBER 2- WRITE PROGRAM TO FIND OUT WHEATHER A STUDENT HAS PASSED OF FAILED IF WE REQURIED A TOTAL  NUMBER OF PERCENTEGE 40 


marks1=int(input("enter the marks :1"))
marks2=int(input("enter the marks :2"))
marks3=int(input("enter the marks :3"))


# check for the total percentage  
total_percentage =(100*(marks1+marks2+marks3))/300

if(total_percentage>=40):
    print("yes are you pass ")

else:
    print("you are faild, try to next year ")    


#  SPAM DETECTION BASIC THINGS

p1="YES THIS WRITE BY NOW "
p2="YES THIS NOT BY IN THIS SAPAM THINGS"
p3="SUBSCRIBE THIS NOW "
p4="CLICK NOW FOR BYIND"

massage=input("enter the your comkment:")

if((p1 in massage) or (p2 in massage) or (p3 in massage)):
    print("this is right by noe ")


else:
    print("this is worng not bying now because this is spam ")



# QUESTION NUMBER 4 - WRITE A PROGRAM TO FIND A WEATHER  GIVEN A USERNAME CONTAINS  LESS THEN 10 CHARACTER

usersname=input("enter the usersname:")

if(len(usersname)<10):
    print("your users name is lass than 10 characters ")

else:
    print("all is well ")    


#  QUESTION NUMBER 5: 


l=["pappu ", "shiv", "rahul jee"]

name=input("enter the name: ")

if(name in l):
    print("your name in list ")


else:
    print("not in list your name")   



# QUESTION NUMBER 6 ; WRITE A PROGRAM TO FIND OUT WEATHER A GIVEN POST IS TAKING ABOUT HARRY  OR NOT

