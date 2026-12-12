class MinStack:

    def __init__(self):
        self.stack=[]
        self.mini=None
        
        

    def push(self, val: int) -> None:
       
        count=val
        if  self.mini==None:
            self.mini=val
            
        
        else:
            
            if val<self.mini:
                count=2*val-self.mini
            self.mini=min(self.mini,val)
    
            
            
        

        return self.stack.append(count)
            
        

    def pop(self) -> None:
       
       
        if self.stack[-1]<=self.mini:
            self.mini=(self.mini*2)-self.stack[-1]
        self.stack = self.stack[:-1]
        if self.stack:
            return self.stack     
        else:
            self.mini=None
      
        return self.stack
        
    

        

    def top(self) -> int:
        t=0
        if self.stack[-1]<=self.mini:
            t=self.mini
        else:
            t=self.stack[-1]
        
        return int(t)
        

    def getMin(self) -> int:
      
        return self.mini
        
