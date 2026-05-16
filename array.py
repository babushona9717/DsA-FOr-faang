from array import*
val=array('i',[1,2,3,4,5,6])
#print(val)

for i in range(0,len(val)):
    print(val[i],end=' ')
print('\n')
for x in val:
    print(x,end=',')
    
print('\n')

val.reverse()

for i in range(0,len(val)):
    print(val[i],end=' ')
    
print('\n')
val.insert(1,50)
val.append(100)
val[0]=8

copyArray= array(val.typecode,(x*2 for x in val))
                 
for i in range(0,len(val)):
   print(copyArray[i],end=' ')
   
print('\n')
copyArray.remove(100)
for i in range(0,len(copyArray)):
   print(copyArray[i],end=' ')
   
print('\n')
val=array('i',[1,2,3,4,5,6,7,8,9])

abc=val[2:5]

for i in range(0,len(abc)):
    print(abc[i],end=" ")

print('\n')
abc=val[::-1]
for i in range(0,len(abc)):
    print(abc[i],end=" ")
    