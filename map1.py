a=[2,4,7,4]
b=[6,3,8,9]
result=map(lambda x,y : x+y ,a,b)
print("the addition of the 2 lists")
print(list(result))
c=[3,7,4,8,9]
def sq(num):
    return num*num
squ=list(map(sq,c))
print("square of numbers in list")
print(squ)