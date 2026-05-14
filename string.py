#indexing string 

# name= "prashantjha"
# print(name[0]) #p
# print(name[1]) #r
# print(name[-1]) #a
# #print(name[15])
# print(name[0:5]) #end-1, 5-1=4 prash
# print(name[1:])#rashantjha
# print(name[:5]) #5-1=4 prash
# print(name[:]) #prashantjha
# print(name[1:8:2]) #8-1=7=rsat
# print(name[::-1]) #reverse of string 


# s= "Python is High level programming Language"
# print(s.lower())
# print(s.upper())
# print(s.swapcase())
# print(s.title())
# print(s.capitalize())

#Formating
# name = "prashant"
# sal= 5000
# age = 28
# print("{} sal is{} age is{}".format(name,sal,age))
# print("{0} sal is {1} age is {2}".format(name,sal,age))
# print("{x} sal is {y} age is {z}".format(x=name,y=sal,z=age))
# A=1
# print(f"{A} is a good boy")

# name ="prashnat"
# for i in name: #i=0:p 
#     print(i)

#i/p:prashant
# o/p: prashnt
# WAP to remove duplicate char
#using the contatination
# name="prashant"
# newname= ""  #prshnt
# for i in name:
#     if i not in newname:
#         newname += i
# print(newname)  

#reverse string
# name= "prashant"
# newname = ""
# N = len(name) #8
# for i in range(N-1,-1,-1):
#      newname += name[i]
# print(newname)        

#palindrome 
#name= "racecar"
# name = "help4code"
# print(name)
# print(name[::-1])
# if name == name[::-1]:
#      print("palindrome")
# else:
#      print("Not Palindrome")

# #vowels and constraint
# vowels = ['a','e','i','o','u']
# name= "Nandini"
# cons = 0
# vow =0
# for i in name:
#     if i in vowels:  
#       vow += 1   
# else:
#       cons +=1
# print("constraint=",cons)
# print("vowels=", vow)       


#anagrames
# i/p: "listen" and "silent"
# o/p: Anagrams

#Count the word in a string
#i/p: This is a sentence
# o/p:4

# name ="This is a sentence"
# count= 1
# for i in name:
#     if i == " ":
#         count += 1
# print(count)  

# a=50
# b=30
# c=20
# d=10
# print((a+b)*c/d)
# print((a-b)*(c/d))
# print(a+(b*c)/d) 

# message  = "gasgg54@#vscsd!s"
# for i in message:
#     if message >=97 and message<=122:
#         continue
#     elif message >= 48 and message <=57:
#          continue
#     else:


# name = "this is a test"
# print(name.title())

# print('nandinijain212'.isalnum())
# print('nandinijain'.isalpha()) #True
# print("7772e".isdigit())
# print("asadaada".islower())
# print(''.islower())
# print("NANDINI".isupper())
# print('My Name Is Prashant'.istitle())
# print(''.istitle())
# print(''.isspace())
# print("Hello".startswith("He"))
# print("Hello".endswith("lo"))

# print("Nandini".find("m"))
# print("Nandini".index("i"))
# print("Nandini jain".count("a"))

'''i=1, j=1,(i,j=2,2)'''
# for i in range(1,4):  #outer loop ==> row
#     for j in range(1,4):  #inner loop ==> col
#         print(i,end=" ")
#     print()  


# n=int(input("Enter the number of rows: "))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print(chr(644+i),end=" ")    #uppercase ascci value 
#     print() 

# n=int(input("Enter the number of rows: "))
# for i in range(1,n+1):
#     for j in range(1,1+i):
#         print("*",end=" ")     
#     print()  

# n=int(input("Enter the number of rows: "))
# for i in range(1,n+1):
#     for j in range(1,n+2-i):
#         print(chr(64+j),end=" ")    #uppercase ascci value 
#     print()

import time
n= int(input("enter the number of rows"))
for i in range(1,n+1):
    print(" "*(n-i),end=" ")   
    for j in range(1,i+1):
        time.sleep(3)
        print("*",end=" ")
    print()       

arr=[1,2,3,4]
result = []





