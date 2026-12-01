class Solution:
    def isUgly(self, n: int) -> bool:
        factors = []
        divisor = 2
        if n <= 0 :
            return False
       
        divisor = 2
        while n%2 == 0:
                #factors.append(2)
                n//=2
        i = 3
        while i<=5 and i *i <= n :
            if n%i ==0:
                #factors.append(i)
                n//=i
            else:
                i+=2
        if n > 5:
            return False    
        return True                                                                                 
        

        
        