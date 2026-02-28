##practice set question of chapter 7 

## write a program print muiltiplication  table of gieven numeber using loop 

n=int(input("enter the number : "))

for i in range(1,11):
         print(f"{n}x{i} ={n*i}")


## QUESTION NUMBER 2 WRITE A PROGRAM  GREAT ALL THE PERSONS NAME STORED IN LIST 
         
## QUESTION NUMBER CHEK NUMBER IS PRIME 

n=int(input("enter the number :"))

for i in range(2,n):
        if (n%i)==0:
                print("number is not prime")


else:
        print("number is prime ")            


#QUESTION NUMBER 3AL NUMBERS USING WHILE- WRITE A PROGTRAM TO FIND THE SUM OF N NATU LOOP 


n= int(input("enter the number:"))
i= 1
sum= 0
while(i<=n):
        sum += i
        i+=1
print(sum )


##problem number 4 - write a program to calculate the factorial number of giev number using loop 

n=int(input("enter the number :"))
product=1
for i in range(1,n+1):
        product=product*i 

print(f"thr factorial; of {n} is {product}")


## QUESTION NUMBER 6 - WRITE PROGRAM TO PRINT THE SATAR IS MOST IMPORANT 

'''
  *
 ***
*****

'''

n=int(input("enter the satar :"))
for i in range(1,n+1):
        print(" "* (n-1),end="")
        print("*"* (2*i-1),end="")
        print("")
        


## nQUESTION NUMBER 7- write a program to multiplication orderd using for loopp 

n=int(input("enter the value:"))

for i in range(1,11):
  print(f"{n}x{i}={n*i}")


# # now print thr table is reverserd 

n=int(input("enter the valuer :"))

for i in range(1,11):
     print(f"{n}X{11-i}={n*(11-i)}")  



     