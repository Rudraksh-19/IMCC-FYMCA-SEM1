arr = [5,10,15,20,25,30,35,40,45,50]
key = 30 

for i in range(len(arr)):
    if arr[i] == key:
        print("Element found")
        break 
else:
    print("Element not found")
        
