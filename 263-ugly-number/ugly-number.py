class Solution:
    def isUgly(self, n: int) -> bool:
        factors = []
        divisor = 2
        if n <= 0 :
            return False
        # while divisor <=n:
        #     if n%divisor == 0 :
        #         factors.append(divisor)
        #         n = n//divisor
        #     else:
        #         divisor+=1
        divisor = 2
        
        while n%2 == 0:
                factors.append(2)
                n//=2
        i = 3
        while i *i <= n :
            if n%i ==0:
                factors.append(i)
                n//=i
            else:
                i+=2
        if n > 2:
            factors.append(n)    
                                                                                            
        

        factor = set(factors)
        print(factor)
        flag = True
        for j in factor :
            if j>5:
                return False
        return flag
        

        