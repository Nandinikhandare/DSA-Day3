 #find biggest number
# def  findBiggesestNumber(sampleArray):
#     biggestNumber = sampleArray[0]
#     for index in range(1,len(sampleArray)):
#         if sampleArray[index]> biggestNumber:
#             biggestNumber = sampleArray[index]
#     print(biggestNumber)

# sampleArray =[5,7,9,2,3,4]
# findBiggesestNumber(sampleArray)  

# def linearSearch(array,target):
#     for i in range(0, len(array)):      #i=0    =====================> O(N)
#         if array[i]== target:            # =====================> O(1)
#             return i        #=====================> O(1)
#     return -1               #===================>O(1)      

# array=[1,2,3,4,8,7,9]
# target= 7  #search the target value i.e 7
# result=linearSearch(array,target)
# if result == -1:
#     print("target value not found")
# else:
#     print("element found at index",result)

'''1.rstrip():To remove spaces at right hand side
    2.lstrip():To remove spaces at left hand side
    3.strip(): To remove spaces both sides '''

# city=input("Enter your city Name:")
# scity=city.strip()
# if scity=='Hydrabad':
#     print("Hello Hydrabadi..Adab")
# elif scity == 'chenni':
#     print("Hello Madrasi...Vanakkam")
# elif scity == 'Banglore':
#     print("Hello kannadiga...shubhodaya")
# else:
#     print("enterd city is invlide")        

# oP:[[100,190,333,323],
#     [122,232,221,111],
#     [223,565,245,764]].


# mylist=[[100,190,333,323],
#          [122,232,221,111],
#         [223,565,245,764]]
# newlist=[]
# for i in range(3):
#     j=0
#     max = mylist[i][j] 
#     for j in range(4):
#         c_max = mylist[i][j]
#         if max < c_max:
#             max = c_max
#     newlist.append(max)
# print(newlist)    


# name= 'prashant*is*a*good*programmer'
# newname = ''  #prashant
# val=''  #***
# for i in name:
#     if i != '*':
#         newname += i
#     else:
#         val += i
# print(newname)
# print(str(val+newname))   

#input: aaabbbbccceeeee
#output: a3b4c3e5

name = 'aaabbbbccceeeee'
newname =''
count= 1
for i in range(len(name)-1):
    if name[i] == name[i+1]:  #i=1:a
        count += 1
    else:
        newname= newname + name[i]+ str(count) 
        count == 1
newname = newname + name[-1] + str(count)           
print(newname)    
