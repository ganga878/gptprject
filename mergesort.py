import time
def mergesort(list):
    if len(list)>1:
        mid=len(list)//2
        left=list[:mid]
        right=list[mid:]
        mergesort(left)
        mergesort(right)
        i=j=k=0
        while i<len(left) and j<len(right):
            if left[i]<right[j]:
                list[k]=left[i]
                i+=1
            else:
                list[k]=right[j]
                j+=1
            k+=1
        while i<len(left):
            list[k]=left[i]
            i+=1
            k+=1
        while j<len(right):
            list[k]=right[j]
            j+=1
            k+=1
    return list
list=[]
n=int(input("enter the size of the list:"))
for i in range(n):
    list.append(int(input(f"enter %d numbers:"%i)))
print("before sorting the list items are:",list)
for i in range(len(list)):
    print(list[i],end=" ")
start=time.time()
list=mergesort(list)
end=time.time()
print("\nafter sorting items are:",list)
print("run time is:",end-start)
