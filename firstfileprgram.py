'''print ('welcome to somaraju in python learing for your great work on the world will see what you made in the new Technology')

program to calculate number of guides
a = 200
b = 100
c = 600 
d = 40 
oneGuddecost = 110
total = a + b + c + d
print (total)
print (total/oneGuddecost)'''


'''program to demonstrate input and output

pin, cash = input ('Enter your pin and cash').split (',')
print ('pin and cash are',pin,cash)
cashValue = int (cash)
print ('Type of cash is: ',type(cash))
atmAmount = 50000
remainingAmount = atmAmount-cashValue
print ('Take your cash',cash, remainingAmount,sep="->",end='\n' "@@@")
print ('Take your cash',cashValue,'Balance in your account is',remainingAmount)
print ('Take your cash {1}, balance in your account is {0}'.format(cashValue,remainingAmount))
print ('Thank you for using ATM', end="\t")
print ('Thank you somaraju for visiting our ATM')'''


'''Arithmetic operators 

a = 7
b = 3
print ('addition',a+b)
print ('subtracation',a-b)
print ('multiplication',a*b)
print ('division',a/b)
print ('flooring',a//b)
print ('remainder',a%b)
print ('power', a**b)'''





#find age of frd

yearofBirth = int(input('please tell your date of year'))
currentYear = date.today().year

age = currentYear - yearofBirth
print ('your age is:',age)
