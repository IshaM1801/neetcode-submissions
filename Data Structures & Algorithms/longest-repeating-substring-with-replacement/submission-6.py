class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        a = {chr(i): 0 for i in range(ord('a'), ord('z') + 1)}
        
        left,right=0,0
        window=0
        l=len(s)
        s = s.lower()
            
        while right<l:
            a[s[right]]+=1
            replacements=right-left+1-max(a.values())
            
            
            while replacements>k:
                a[s[left]]-=1
                    
                left+=1
                replacements=right-left+1-max(a.values())
            
            
            window=max(window,right-left+1)
            right+=1
            

      
        return window
        