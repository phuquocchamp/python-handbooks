def sum_n(n): 
    ans = 0
    for i in range (0, n+1):
        ans = ans + i
    return ans
    


ll = sum_n(100)

print(f"Sum from 1 to ${100} is: ${ll}")