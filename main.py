def prime (n) :
    itrat = 0
    print ('The number entered by the user is:' ,n)
    itrat +=1
    print('The number of iterations is:' , itrat)

prime(10)
prime(20)
print('with any input our code will not change')
def OnTime(n):
    iteration=0
    for i in range(1,n+1):
        iteration+=1
    print("When n is",n,"Iterations = ",iteration)
OnTime(10)
OnTime(20)
OnTime(42)

print("/n with every 'n' the time taken and iterations will increase")