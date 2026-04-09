nterms=int(input("How terms you want : "))
n1=0
n2=1
counter=2
if nterms<=0 :
    print("please enter positive numbers")
elif nterms==1:
    print(n1)
else :
    print(n1,",",n2,end=",")
    while counter<nterms:
    n3=n1+n2
    print(n3,end=",")
    n1=n2
    n2=n3
    counter=counter+1


