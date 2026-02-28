#PRACTICE. set 
#write a program to creat a dictionary of hindi words with values as the their english 
words={

    "mat":"chataie",
    "cat":"bili",
}

word=input("enter the word you want to those meaning:")
print(words[word])
question 2
# write aprogram to input eight number from the user and display the unique  number (once )

s=set()
n=input("enter the number:")
s.add(int(n))
n=input("enter the number:")
s.add(int(n))
n=input("enter the number:")
s.add(int(n))
n=input("enter the number:")
s.add(int(n))
n=input("enter the number:")
s.add(int(n))
n=input("enter the number:")
s.add(int(n))
n=input("enter the number:")
s.add(int(n))

print(s)

#Question number3 - 
s=set()
s.add(18)
s.add("18")
print(s)

#Question number 4 FOR THE INTERVIEW PURPOSE MOST IMPORTANT QUESTION SO DO THIS 
s=set()
s.add(20)
s.add(20.0)
s.add("20")
 
print(s)
print(len(s))

# Question number-5 creat an empty dictionary allow 4 friends to enter their favirite languges as value and use keys as their name are unique 



name=input("enter the friends name:")
lang=input("enter the languge name :")  # this is the empty dictionary 

d.update({name:lang})
name=input("enter the friends name:")
lang=input("enter the languge name :")

d.update({name:lang})
name=input("enter the friends name:")
lang=input("enter the languge name :")

d.update({name:lang})
name=input("enter the friends name:")
lang=input("enter the languge name :")

d.update({name:lang})

print(d)


# Question number 7- 