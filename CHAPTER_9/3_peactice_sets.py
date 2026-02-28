f=open("poem.txt")
content=f.read()
if("tinkle"in content):
    print("the word twinkle is present in this contnet ")

else:
    print("the word tinkle is not present in the contnet ")
f.close()
