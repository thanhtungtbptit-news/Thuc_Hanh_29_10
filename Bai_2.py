from functools import reduce 
mylist1=[10,20,30,40,50]
sum_list=reduce(lambda x,y: x + y ,mylist1)
print("The sum of the list elements is:", sum_list) 

mylist2=[1,7,11,13,17,19,23,29,31,37,41,43,47]
result= [x+y for x,y in zip(mylist1,mylist2)]
print("The sum of two lists element by element is:", result)

n=1
for i in range(1,n+1):
    for j in range(i):
        print("*",end="")
    print()