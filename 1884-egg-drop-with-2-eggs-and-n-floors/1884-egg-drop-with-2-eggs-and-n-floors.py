class Solution:
    def twoEggDrop(self, n: int) -> int:

        # this is known as Triangular rule 
        count=0
        floor=0
        while floor<n:
            count+=1
            floor+=count
        
        # while (count*(count+1)//2<n):
            # here i used mathimatical formula 
            # k(k+1)/2<n
    
            # count+=1
        return count