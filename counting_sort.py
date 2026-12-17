import array
def counting_sort(arr,k):
    n =len(arr)
    count = [0] * (k+1)
    sorted_array = [0] * (n)
    for i in range(n):
        count[arr[i]]+=1
    for i in range(1, k+1):
        count[i] += count[i-1]
    for i in range(n-1,-1,-1):
        count[arr[i]]-=1
        sorted_array[count[arr[i]]] = arr[i]

    for i in range(n):
        arr[i] = sorted_array[i]
    return arr

if __name__ == "__main__":
    arr = array.array("i",[9,2,5,1,8,6,3])
    k = max(arr)
    print(counting_sort(arr,k))
    