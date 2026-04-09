
# funcion programes 

'''number1 = 19
number2 = 18
number3 = 22

if(number1%2==0) :
    print ('{} is evne'.format(number1))
else:
    print ('{} is odd'.format(number1))
if(number2%2==0) :
    print ('{} is evne'.format(number2))
else:
    print ('{} is odd'.format(number2))
if(number3%2==0) :
    print ('{} is evne'.format(number3))
else:
    print ('{} is odd'.format(number3))'''


'''def evenOrOdd(number) :
    if(number%2==0) :
        print ('{} is evne'.format(number))
    else :
        print ('{} is odd'.format(number))

evenOrOdd(19)
evenOrOdd(18)
evenOrOdd(22)'''

'''def luckyNumber (number) :
    number = 20
    return number

number = 10
print (luckyNumber(number))
print (number)'''




numbers = [10,11,23,22,80,87]
result = filter (lambda num:num%2==0,numbers)
print (list(result))





