import array



def merge(arr,st,end):
    pass





def mergesort(arr,st,end):
    n= len(arr)
    if n <= 1 :
        return arr
    else:
        mid = (st + end)//2
        mergesort(st,mid)
        mergesort(mid+1,end)
        merge(st,mid,end)

    







if __name__ == "__main__":
    arr = array.array("i",[])
    n = int(input("enter the size of the array : "))
    print("*"*34)
    for i in range(n):
        user_input=int(input("enter element in the array : "))
        arr.append(user_input)
    print(arr)