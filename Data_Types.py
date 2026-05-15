# %%
#List
print("""Strings are immutable but lists are mutable.\nSaare functions mein OG list mein changes hote hain""")
friends = ["Sadisha", "Harshita", 99, False, 2.02]

print(friends[0])
friends[0] = "Sasneha"
friends.append("Sadisha")
print(friends)

l1=[1,3,63,235,656,12,0]   #saare functions mein OG list mein changes hote hain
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





# %%
#Tuples
print("Tuples is a collection and immutable")

