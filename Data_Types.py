# %%
#======================================================================
#List
#======================================================================

print("""Strings are immutable but lists are mutable.\nSaare functions mein OG list mein changes hote hain""")
friends = ["Sadisha", "Harshita", 99, False, 2.02]

print(friends[0])
friends[0] = "Sasneha" # modify
friends.append("Sadisha")  #add to the end
print(friends)
print(len(friends))
print("Sadisha" in friends)  
print(friends.count("Sadisha"))
print(friends.count(False))

#iteration
for item in friends:
    print(item)

for i in range(len(friends)):
    print(i, friends[i])



l1=[1,3,63,235,656,12,0]   #saare functions mein OG list mein changes hote hain
print("The sum of the list is ", sum(l1))
l1.sort()
print(l1)
l1.reverse()
print(l1)
l1.insert(2, 3333)
print(l1) #insert 3333 at index 2
print(l1.pop(2))#delete elemenet at index 2 and return the val
print(l1)
l1.remove(63)
print(l1)

#Add
l2=l1+l1
print(l2)





# %%
#======================================================================
#Tuples
#======================================================================
print("""Tuples is a collection and immutable, hence even after any functions run, it won't return a new changed tuple. 
Same functions as list except no remove, pop, insert, etc""")

a=()
print("a is an empty tuple", type(a))

b=(1,)
print("b is an one element tuple", type(b))

c=(1,3,"Sadisha", False, 22.98,1,3) #cannot do as immutable c[0]=65

c.count(1)   #No of count in tuple
c.index(3) #returns the index of FIRST occurance

new_tuple = c + ("Python", "Java")
print(new_tuple)

print("\nRepetition:")
print(c * 2)

#Nested Tuple
print("\nNested Tuple:")
nested = (1, 2, ("A", "B"), 3)
print(nested)
print(nested[2])
print(nested[2][1])



# %%
#======================================================================
#DICTIONARY
#======================================================================

print("""Dict is a collection of key-value pair\n
      It is unordered\n
      Mutable\n
      Indexed\n
      Cannot contain duplicates""")

d={}
print(type(d))

a={"key":"value", "Sadisha":"Bubu", "Harshita":"Boo", "marks":"100", "list":[1,2,3], 0:"Hau"}
print(a)

print(a["key"])
print(a["list"])

print(a.values())
print(a.items())
print(a.keys())


marks={"Sadisiha":100, "Sasneha":55, "Harshita":90}
print(marks, type(marks))
marks.update({"Sadisha":99})
print(marks)
print(marks.get("Sasneha"))
print(marks["Sasneha"])
print("Difference between get and [] is what they return when key not found. Eg is shown below")
print(marks.get("H")) #Prints None
print(marks["H"]) #Returns an error


marks["Sasneha"] = 75
print(marks)


marks.pop("Harshita")
print(marks)

print("\nRemove Last Item:")
marks.popitem()
print(marks)


print("\nDelete Item:")
del marks["Sasneha"]
print(marks)

marks.update({
    "Python": 99,
    "Java": 88
})
print(marks)


print("\nIterating Keys:")
for key in marks:
    print(key)
    
    
print("\nIterating Values:")
for value in marks.values():
    print(value)


print("\nIterating Items:")
for key, value in marks.items():
    print(key, "->", value)
    

print("\nMembership Check:")
print("Sadisha" in marks)
print("C++" in marks)


print("\nCopy Dictionary:")
new_marks = marks.copy()
print(new_marks)



temp = {
    "A": 1,
    "B": 2
}
print("\nBefore Clear:")
print(temp)
temp.clear()
print("After Clear:")
print(temp)



print("\nNested Dictionary:")
students = {
    "student1": {
        "name": "Sadisha",
        "marks": 100
    },
    "student2": {
        "name": "Harshita",
        "marks": 90
    }
}
print(students)
print(students["student1"]["name"])

#you can also

d1={}
name=input("Enter name: ")
mark=input("Enter marks: ")
d.update({name: mark})
# %%
#======================================================================
#Set
#======================================================================
print("""Set is a collection of unique values
Properties of Set:
1. Unordered
2. Mutable
3. Unindexed
4. Cannot contain duplicate values
""")

e=set()  #empty set
numbers = {1, 2, 3, 4, 5, 5, 2}

print("Original Set:")
print(numbers)

# Duplicate values automatically removed


print("\nLength of Set:")
print(len(numbers))


print("\nAdd Element:")
numbers.add(10)
print(numbers)


print("\nUpdate Set:")
numbers.update([20, 30, 40])
print(numbers)


print("\nRemove Element:")
numbers.remove(3)
print(numbers)


print("\nDiscard Element:")
numbers.discard(100)   # No error if item not found
print(numbers)


print("\nPop Element:")
numbers.pop()   # Removes random item
print(numbers)


print("\nMembership Check:")
print(2 in numbers)
print(100 in numbers)


print("\nIterating Through Set:")
for item in numbers:
    print(item)


print("\nUnion:")
a = {1, 2, 3}
b = {3, 4, 5}
print(a.union(b))
# OR
print(a | b)


print("\nIntersection:")
print(a.intersection(b))
# OR
print(a & b)


print("\nDifference:")
print(a.difference(b))
# OR
print(a - b)


print("\nSymmetric Difference:")
print(a.symmetric_difference(b))
# OR
print(a ^ b)


print("\nCopy Set:")
new_set = numbers.copy()
print(new_set)


print("\nClear Set:")
temp = {1, 2, 3}
print("Before Clear:", temp)
temp.clear()
print("After Clear:", temp)


print("\nSubset:")
x = {1, 2}
y = {1, 2, 3, 4}
print(x.issubset(y))

print("\nSuperset:")
print(y.issuperset(x))

print("\nDisjoint Set:")
p = {1, 2}
q = {5, 6}
print(p.isdisjoint(q))
