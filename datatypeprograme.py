# Data type program
print ('Data type')

#Numeric (int, float, complex)
marks = 455
percentage = (marks/600)*100
print ('percentage',percentage)
print (type (marks))
print (type (percentage))

#x+yj
X = 10 + 5J

print (type (X))
print (X.real)
print (X.imag)
print (X.conjugate())

#Strings
channelName = "somaraju techs"
print (len(channelName))
statement = "suresh techs is a youtube channel started in 202, let's pelase subscribe and motivated sureshfor more videos"
print ("Accessing elements from string")
print (channelName)
print (channelName [-3])
print (channelName [1:4])
print (channelName[5:10:2])
channelName="sresh is awesone" * 3 
print (channelName)

#list
print ('===List====')
#Telugu,mathsk, social, science, english
marks=[50,20,90,65,98]
print (marks)
friends=["Nandu","mohan raja ramesh koti","suresh chinna nani"]
print ('friends count',len(friends))
print (friends)
dislikers =[]
print (dislikers)

bioDataList = [27,"99999","addres",friends]
print (bioDataList)
print ('scond friend',friends[1])
print ('last frinds',friends[-1])
print (bioDataList[3][2])

friends.append ("Robin")
print (friends)

friends.extend (["RANI","HARSHA"])
print (friends)
del friends[1]
print (friends)


marks = (20,50,80,97,67)
print (type(marks))
friends=("nanudu","raj","kumar")

#Boolean
print ('=====Boolean====')
subscribed = True
print (type(subscribed))
followed = False
print (followed)

a = 100
b = 100

print (a==b)
print (bool (a))

#set
 
print ('===set===')
anchors = {"udayan banu","suma akka","pradeep anna","ravi anna"}
print (anchors)
print (type(anchors))
anchors.add ("somaraju")
print (anchors)
anchors.update (["raja","ram"])
print (anchors)
anchors.discard ("somaraju")
print (anchors)
#anchors.remove("ramu")
print (anchors)

print (anchors.pop())


anchors.clear()
print (anchors)

print ('UNION')

a = {10,20,30,40}

b = {20,80,70,100}

abunion = a.union (b)
print (abunion)
abIntersection = a.intersection (b) # or (a & b) write

abDifference = a.difference (b)
print (abDifference)

bioData = {"name":"somaraju","address":'so and so','subscribed':True}
print (bioData)

information = {"chennel":"suresh techs","info": bioData}
print(information)

print (information["chennel"])
print (information.get("chennel"))

D1 = {12:{'class':'b.com fy','percentage':78.50
},
 14:{'class':'b.com fy','percentage':78.70},
 15:{'class':'b.com fy','percentage':88.50}
 }

rollNumber = int(input('enter your roo number'))
percentage = D1[rollNumber] ["percentage"]
if (percentage>40) :
    print('passed')
else:
    print('failed')






















