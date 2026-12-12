class Solution:
    def isvalid(self,given:dict,found:dict,s:str,left:int,right:int) -> bool:
        
            
        for k,v in given.items():
            
            if found.get(k, 0) >= v:
                continue
            else:
                return False
        return True

    def minWindow(self, s: str, t: str) -> str:
        
        given={}
        found={}
        result=[]
        for i in t:
            if i not in given:
                given[i]=0
            given[i]+=1
        if len(s)==len(t):
            for i in s:
                if i not in found:
                    found[i]=0
                found[i]+=1
            if self.isvalid(given,found,s,0,len(s)-1)==True:
                return s
            else:
                return ""
        left,right=0,-1
        l=len(s)-1
        flag=0
        le=l+1
        while right<l:
            while right<l and self.isvalid(given,found,s,left,right)==False:
                
               
                
                right+=1     
                if s[right] not in found:
                    found[s[right]]=0
                found[s[right]]+=1             
            
            while  self.isvalid(given,found,s,left,right)==True: 
              
                found[s[left]]-=1
                left+=1 
            
                flag=1      
            if right-left-1<le:
                le=right-left-1
                result.append((left-1,right))
        
          
        if len(result)>0:
            (left,right)=result[-1]
        else:
            return ""
        if flag==0:
            return ""
        ans=""
        for ind,i in enumerate(s):
            if ind>=left and ind<=right:
                ans+=i
        return ans
        