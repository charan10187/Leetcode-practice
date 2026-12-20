class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        possible = {0}
         # to store the fib of stone list 

        for stone in stones:
            # here iterating the list so that the existing values in possible 
            # are add with the stone list  
            possible |= {x + stone for x in possible}

            # to avoid the duplicates |= union in set which helps to avoid the duplicates  


        total = sum(stones)   #adding all the stone list values 

        return min(abs(total - 2 * s) for s in possible)

        # here total value is removed by every element present in the possible set 
        # BODMAS rule 2
        # using the min we take the minimum value present in the set
