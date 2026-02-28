
def rem(l,word):
    for item in l:
        l.remove(word)
        return l
    
l=["harry", "rohan","shubam","an "] 

print(rem(l,"an"))
