#oops

class bottle :
    #properties/state
    id=1
    color="red"
    capacity=1
    hight=10

    #constructor

    def  __init__(self,color,capacity) :
        self.color=color
        self.capacity=capacity
        print ('constructor')
    
    #functions/behavior
    def wash () :
        print ('wash')
    def setcap () :
        print ('setcap')
    def fillwater () :
        print ('fillwater') 
    #object creation
    bottle1 = bottle ("green",2)
    bottle2 = Bottle ("pink",3)
    print (bottle1)
    print (bottle1.color)
    

    print ('========child class ======')


    class copperBottle (Bottle) :
        def morningWater ():
            print ('morningWater')

    print(copperBottle.companyName)
    Copper1 = copperBottle()
    Copper1.wash()
    





