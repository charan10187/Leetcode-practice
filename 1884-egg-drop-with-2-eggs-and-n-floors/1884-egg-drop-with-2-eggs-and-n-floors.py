class Solution:
    def twoEggDrop(self, n: int) -> int:
        count=0

        while (count*(count+1)//2<n):
            count+=1
        return count