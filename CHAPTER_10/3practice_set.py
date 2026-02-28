class Programmer:
    company ="microsoft"
    def __init__(self,name,salary,pin ):
        self.name=name
        self.salary=salary
        self.pin=pin


p=Programmer("Harry",120000,5762584)
print("p.name,p.salary,p.pin,p.compny")        
r=Programmer('harry',120000,5762584)
print(r.name,p.salary,p.pin,p.compny)



#Q2- write a class "calculater capable of finding squre , cube and squre  root a  number "

class  calculater:
    def __init__(self, n):
        self.n = n

    def square (self):
        print(f"the square is {self.n*self.n}")      
    def cube (self):
        print(f"the cube is {self.n*self.n*self.n}")      
    def squareroot(self):
        print(f"the squarerooty is {self.n**1/2}")      
    
a=calculater (4)        
a.square()
a.cube()
a.squareroot()


#Q3-- create the  a class attributes a; create an object from the  it  and set a directly using the object =0.  does this change  the class attributes  

class demo:
    a=4

o= demo()
o.a=0

print(o.a)
print(demo.a)



#write aclass  trian which has methods to book  a ticket get  status (no of sets )
# and get fare information of train running under the indian trian railway 

class train :
     def book (self):
         pass
     def getstatus(self, trainno):
         pass 
     def getfare(self, trianno,fro,to):
         pass 
     

#


