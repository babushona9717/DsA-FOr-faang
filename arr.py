from array import*
bitti=array('i',[12,23,4,3,21,45,34,21])

#n=int(input('ENter a Number :'))

#for i in range(0,n):
 #   bitti.append(int(input('Enter next input')))
    
#for x in bitti:
#    print(x,end=' ')
def linearSearch(arr,x):
    for i in range(len(bitti)):
        if bitti[i]==x:
            return i
    return -1

## Function Calling
x=int(input())
result=linearSearch(bitti,x)
print("Element at index",result)


