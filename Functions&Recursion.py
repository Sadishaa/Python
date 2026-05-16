#====================================
#FUNCTIONS
#====================================

print("FUNCTIONS !!! is a group of statements performing a task")

#function def
def greet(f, n):  #f, n are parameters
      print(f"My first function with {f} {n}")
      
greet("Sadisha", "Sasneha")  #Call the function by passing arguments i.e func call


# %%
print("FUNCTIONS !!!")

def greet(f, n):   # parameters
    b=2+3
    print(f"My first function with {f} {n}")
    #return b

# Taking input
firstname = input("Firstname: ")
lastname = input("Lastname: ")

# Calling function with arguments
greet(firstname, lastname)
print("All functions return none by default unless specifically made to return")





# %%
#====================================
# RECURSION
#====================================

print("""A function that calls itself as fact(5)=5*fact(4)""")

def fact(n):
    if n==1 or n==1:  #baseline
        return 1
    else:
        return n*fact(n-1)

n=int(input("Enter a number"))
print(fact(n))
# %%
