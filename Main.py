import random

i  = random.randint(1,100)

while True: 
     n = int(input("enter a number  between 1 to 100 : ")) 
            # here int as datatype outside for taking only integer  
     if n<1 or n>100 :
         print("Invalid NUmber Try again : ")
     elif n < i:
        print ("number is to low:")
     elif n > i:
        print("numgber is to high :")    
     else:
        print("you win :")
        break 
print("the number was ",i)
print("congratulartions !! ")