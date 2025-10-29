list1=["Tung","Tam","Lam","An","Manh"]
print ("Before change :",list1[0:5])
list1[0]="Thanh"
print ("After change:",list1)
list1[0:1]=["Long","Duong"]
print("After change 2:",list1)

mylist=[20,40,60,80,100]
mylist = list(map(lambda x: x + 25, mylist))
print ("After map:",mylist)
for index,value in enumerate (mylist):
    mylist[index]=value+5
print("After map 2 : ", mylist)
