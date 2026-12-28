class Solution:
    def numDecodings(self, s: str) -> int:
        l=len(s)
        dp=[0]*(l+1)
        dp[0] = 1

        if s[0]!='0':
            dp[1]=1
        else:
            return 0
        
        for i in range(2,l+1):
            if s[i-1]!='0':
                dp[i] += dp[i-1]
            sd = int(s[i-2:i])
            if 10 <= sd <= 26:
                dp[i] += dp[i-2]
        return dp[l]