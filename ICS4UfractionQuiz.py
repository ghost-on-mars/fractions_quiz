#April 2, 2026
from fractions import Fraction as fr
import random
symbols=['+', '-', 'x', '÷']
class fraction:
    #constructer
    def __init__(self, n,d):
        self.n=n
        self.d=d
    #main method
    def quiz(self):
        operations=[self.add, self.subtract, self.multiply, self.divide]
        op=random.randint(0, 3) #picks a random operation
        ans=(operations[op](N2,D2)) 
        #print(ans)
        if '/' not in ans: #if theres no /, aka its a whole number
            print('answer is a whole number. generating new numbers')
            return False
        str1= self.str(N,D)
        str2=self.str(N2,D2)
        while True: #keeps repeating until they quit or enter a valid guess
            inputguess=input('what is '+ str1 + symbols[op] + str2 + ' in lowest terms? (in the format n/d) ') #('what is', str1, symbols[op], str2, 'in lowest terms? (in the format n/d)') 
            if inputguess == 'stop':
                print('goodbye')
                quit()
            if '/' not in inputguess:
                print('not a fraction')
            else:
                inputsplit=(((inputguess.split(' '))[-1]).split('/')) #seprates the input to a list of just the numerator and the denominator 
                break
        
        if inputguess == ans: #change this to using the equals method!!!!!!!
            print('correct!')
        elif self.reduce(int(inputsplit[0]), int(inputsplit[1])) == ans: #if once its reduced it equals the answer
            print('incorrect, it was not in lowest terms. the answer in lowest terms is', ans)
        else: #if its just wrong
            print('incorrect. the answer was', ans)
        return False #i just used false again for once it finishes the question
    #methods
    def reduce(self,n,d):
        #reduces the fraction to lowest terms
        reduced=(str(n/d)).split('.') #divides it then splits it at the decimal to get the whole number and the remainder
        newN=n-(int(reduced[0])*d) #new numberator = numerator - the whole number part * the denom
        f= fr(newN, d) #simplifies it
        if reduced[0]=='0' or reduced[0]=='-0': #if theres no whole number/ it cant be converted to a mixed number
            return str(f) #just returns the fraction part (instead of '0 n/d')
        else:
            return str(reduced[0])+ ' ' + str(f)
    
    """def equals(self, n,d,n2,d2): #using this to vcheck if the answer is correct just makes extra work tbh
        '''if fr1==inputguess: #inputguess is undefined
            return True
        else:
            return False'''
        
        r1=self.reduce(N,D)
        r2=self.reduce(N2,D2)
        if r1==r2:
            return True
        else:
            return False"""

    def str(self, n, d):
        #formats it as a str
        return str(n)+'/'+str(d)

    def add(self,n2,d2):
        #adds the fractions then reduces them
        sumN=(self.n*d2)+(self.d*n2)
        sumD=self.d*d2
        return self.reduce(sumN,sumD)
    
    def subtract(self,n2,d2):
        #subtracts the fractions then reduces them
        sumN=(self.n*d2)-(self.d*n2)
        sumD=self.d*d2
        return self.reduce(sumN,sumD)
    
    def multiply(self,n2,d2):
        #multiplies the fractions then reduces them
        sumN=self.n*n2 
        sumD=self.d*d2
        return self.reduce(sumN,sumD) 
    
    def divide(self,n2,d2):
        #divides the fractions then reduces them
        sumN=self.n*d2 
        sumD=self.d*n2
        return self.reduce(sumN,sumD) 
print('type stop to quit at any time')
while True:
    while True: #keeps repeating 
        N = random.randint(1, 15) 
        D = random.randint(1, 15) 
        f1=fraction(N,D)
        if '/' in f1.reduce(N,D):#if theres a / aka its not a whole number
            break #end this loop and move on to generating the second fraction
    while True: #generates the second fraction
        N2 = random.randint(1, 15) 
        D2 = random.randint(1,15) 
        #print(N2, D2, 'reduced', f1.reduce(N2,D2))
        if '/' in f1.reduce(N2,D2):#if theres / aka its not a whole number
            break
    if f1.quiz()!=False: #checks if it returns false, which it does when the answer is a whole number, or when the question has been answered
        f1.quiz() #starts the quiz. and if its a whole number or it finished the question the loop generates new fractions