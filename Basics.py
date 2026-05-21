#Python Baiscs
# %%
# String functions
#User input takes in string, you need to convert using int(input())

print("a", end="")
print("b", end="")

course = "Sadisha Sasneha"

print(course[0])
print(course[-1])
print(course[:])
print(course[0:9:2])  #Step
print(course[:3]) #DOESNT INCLUDE 3
print(course[3:])
print(course[1:-1]) #Doesn't include -1, so prints all fromm index 1
print(len(course))
print(course*3)

print(course.upper())
print(course.lower())
print(course.title())
print(course.find("Sad"))   # returns index
print(course.replace("S", "SS"))
print(course.find("Sad"))       # Starting index
print(course.count("a"))        # Count occurrences
print(course.startswith("Sad")) # True/False
print(course.endswith("ha"))    # True/False
print ("isha" in course)        # True/False
print("sad" not in course)      #T/F -> casse sensitive 


text = "   Hello World   "

print(text.strip())    # Remove both side spaces
print(text.lstrip())   # Left only
print(text.rstrip())   # Right only


course = "Python Java FastAPI"

print(course.split())        # Split into list



words = ['I', 'love', 'Python']    

print(" ".join(words))      #joining




# %%
# Numbers
import math

print(10/4)
print(10//4)  #ignore decimal
print(10**4)
print(1+2j)   #complex numbers
#x+=3 
print(round(2.9))
print(abs(-2.9))

print(math.ceil(2.2))
print(math.floor(2.2))
print(math.factorial(4))    #only integers

a, b = eval(input("Enter two numbers: "))  #Evaluation
c = eval(input("Enter a number"))
print(c+c)
print(a)
print(b)



# %%
#Type Conversion

x= input("x: ")
print(type(x))
y=int(x)+1
print (f"x: {x}, y: {y}")    #format
print(bool(0))
print(bool(1))
print(bool(" "))  #Falsy because empty string
print(bool("2"))  # Anything inside the string is True
# None



#Primitive Types : String, Int, float, complex, boolean
##### FUNNNN !!!!
print(bool("False"))   # Hint: Non-empty string




# %%
#Comparator
print( 0>2)
print( 0>=2)
print( 0!=2)
print( "bag" > "apple")
print("bag" == "BAG")
print(ord("b"))
print(ord("B"))



# %%
#Conditional Statements

temp=35
if temp>30:
    print("Warm")
    print("Hydrate")
elif temp<30 and temp>25 :
    print("Cool")
else:
    print("Freeze")
    



# %%
# OPERATORS 
a = 10
b = 3

print(" Arithmetic Operators")
print("a + b =", a + b)     # Addition
print("a - b =", a - b)     # Subtraction
print("a * b =", a * b)     # Multiplication
print("a / b =", a / b)     # Division
print("a // b =", a // b)   # Floor Division
print("a % b =", a % b)     # Modulus
print("a ** b =", a ** b)   # Exponentiation

print(" Comparison Operators ")
print("a == b :", a == b)   # Equal
print("a != b :", a != b)   # Not Equal
print("a > b  :", a > b)    # Greater Than
print("a < b  :", a < b)    # Less Than
print("a >= b :", a >= b)   # Greater or Equal
print("a <= b :", a <= b)   # Less or Equal

print(" Assignment Operators ")
x = 5
print("Initial x =", x)
x += 2
print("x += 2 ->", x)
x //= 2
print("x //= 2 ->", x)


print("Logical Operators")
age = 22
print("age > 18 and age < 30 :", age > 18 and age < 30)
print("age > 50 or age < 25 :", age > 50 or age < 25)
print("not(age > 18) :", not(age > 18))                       #End is unary 
print("Eligible" if age>=18 else "Not Eligible")

print("""Boolean is Short-circut evaluation i.e if incase of and, 
      if first operand is false, it doesn't move forward or evaluate forward as 0 AND x is always 0""")


print("Membership Operators ")
text = "Python Programming"
print("'Python' in text :", "Python" in text)

print("'Java' not in text :", "Java" not in text)

print("Identity Operators")

list1 = [1, 2, 3]
list2 = list1
list3 = [1, 2, 3]

print("list1 is list2 :",
      list1 is list2)

print("list1 is list3 :",
      list1 is list3)

print("list1 == list3 :",
      list1 == list3)



print(" Bitwise Operators ")
m = 5    # Binary: 101
n = 3    # Binary: 011

print("m & n =", m & n)   # AND
print("m | n =", m | n)   # OR
print("m ^ n =", m ^ n)   # XOR
print("~m =", ~m)         # NOT
print("m << 1 =", m << 1) # Left Shift
print("m >> 1 =", m >> 1) # Right Shift

print("Operator Precedence ")
result = 2 + 3 * 4
print("2 + 3 * 4 =", result)
result2 = (2 + 3) * 4
print("(2 + 3) * 4 =", result2)


# %%
#Loops
print("LOOPS !!!!")

hi=True  # change to False to check
for num in range(3):
    print("I run from 0 to 2 (not including 3)", num, "*"*(num+1))  
    if hi:
          print("hi")
          break 
else:
      print("Attempted 5 times")
 
cart =[1,2,3,4,5,6,7]     
for item in cart:
      print(item)

# %%
#Nested Loop
for x in range(4):
      for y in range(3):
            print(f"({x}, {y})")
      
# %%
#while loop
number = 100
while number >0:
      print(number)
      number //=2
      

while(i<6):
      print(i)
      i+=1

# %%  
command =" "
while command.title() != "Stop":
      command = input(">")
      print("ECHO", command)
#Use break to exit an infinite loop

# %%
print("Range function")
for num in range (1, 50):
      if(num%2==0):
            print(num)


# %%

#================================
#LAMBDA FUNCTIONS : Mini functions usually used as arguments for higher order functions like map, filter, reduce.
#Actually use when you want oneliner
#==========================

# def double(x):
#     return x*2


def appl(function1, value):  
      return 6 + function1(value) 
print(appl(lambda x: x*x*x, 2)) #function passed as arguments

double = lambda x: x*2  # x leta hai and x*2 deta hai
avg = lambda x, y: (x+y/2)
print(double(5), avg(5,11))