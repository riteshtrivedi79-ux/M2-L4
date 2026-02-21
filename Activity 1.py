a=input("enter a word - ")
b=input("which letter do you want to check?  - ")
i=0
count=0
while(i<len(a)) :
    if(a[i]==b) :
        count=count+1 
    i=i+1

print ("the number of times ", b, "has occured is", count)
