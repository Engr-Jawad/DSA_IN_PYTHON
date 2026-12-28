import array
def counting_sort(arr,exp):
    n = len(arr)
    count = [0] * 10
    output = [0] * n
    for i in range(n):
        digit = (arr[i] // exp) % 10
        count[digit]+=1
    for i in range(1,10):
        count[i]+= count[i-1]

    for i in range(n-1,-1,-1):
        digit = (arr[i] // exp) % 10 
        output[count[digit] - 1] = arr[i]
        count[digit] -= 1
    for i in range(n):
        arr[i] = output[i]

def radix_sort(arr):
    if not arr:
        return arr
    max_value = max(arr)
    exp = 1 
    while max_value // exp > 0 :
        counting_sort(arr,exp)
        exp *= 10
    return arr

if __name__ =="__main__":
    arr = array.array("i",[])
    size = int(input("enter the size of the array : "))
    for i in range(size):
        user_input = int(input("enter the number  in the array : "))
        arr.append(user_input)
    print("Original array : ",arr)
    radix_sort(arr)
    print("Sorted array : ",arr)

