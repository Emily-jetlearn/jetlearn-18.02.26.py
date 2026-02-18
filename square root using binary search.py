#use binary search to find teh square root of a number with using math.sqrt()
x = int(input("enter a number"))
low = 0 
high = x
ans = 0
while low<= high:
    mid = (low + high)/2
    if mid*mid == x:
        print("the square is: " + str(mid))
        break
    elif mid*mid < x:
        ans = mid
        low = mid + 1
    else:
        high = mid - 1

else:
    print("the square root is " + str(ans))
        
