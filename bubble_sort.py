import array
"""
time complexity 
best ,averag and worst case O(n**2)
space complexity 
O(1)
"""
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j] < arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]
    return arr



# optimized bubble sort 
# time complexity 
# best case ---> O(n)
# average and worst case ---> O(n**2)
def Optimized_bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        flag = False
        for j in range(0,n-i-1):
            if arr[j] > arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]
                flag = True
        if not flag:
            break
    return arr



if __name__ == "__main__":
    n = int(input("enter the size of the array : "))
    arr = array.array("i",[])
    for i in range(n):
        user_input = int(input("enter element in the array : "))
        arr.append(user_input)
    
    # print("Sorted array : ",bubble_sort(arr))
    print(Optimized_bubble_sort(arr))