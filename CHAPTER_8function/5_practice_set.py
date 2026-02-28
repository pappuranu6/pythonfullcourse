# PRACTICE SETS
#Q1. find the three number find to the greatest number  

def greatest(a,b,c):
    if (a>b and a>c):
        return a
    elif(b>a and b>c):
        return b 
    elif(c>a and c>b):
        return c 
    
    a=1
    b=32
    c=3
    print(greatest(a,b,c))

#Q1.write a program to find fuction to print  n lines  of the following patterns 

def patterns(n):
    if(n==0):
        return 
    print("*" * n)
    patterns(n-1)

patterns(5)    



#Q1. write python function which converts inches to cm 

def inch_to_cms(inch):
    return inch * 2.54 

n= int(input("ente the value in inches :"))

print(f"the correspoding value in cms is {inch_to_cms(n)}")



#Q1. write apyhton function to remove a given word from a list and script  it at the same  time 


def rem(l,word):
    for item in l:
        l.remove(word)
        return l
    
l=["harry", "rohan","shubam","an "] 

print(rem(l,"an"))
