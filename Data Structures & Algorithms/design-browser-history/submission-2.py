class BrowserHistory:
    h={}
    time=0
    ct=0

    def __init__(self, homepage: str):
        h=self.h
        self.time+=1
        h[self.time]=homepage
        self.ct=self.time
        
        
    def visit(self, url: str) -> None:
        h=self.h
        for i in range(self.ct+1,self.time+1):
            del h[i]
        self.ct+=1
        self.time=self.ct
        h[self.time]=url
    def back(self, steps: int) -> str:
        if self.ct-steps<1:
            self.ct=1
            return self.h[1]
        else:
            a=self.ct-steps
            self.ct=self.ct-steps
            return self.h[a]
    def forward(self, steps: int) -> str:
        if self.ct+steps>=self.time:
            self.ct=self.time
            return self.h[self.time]
        else:
            a=self.ct+steps
            self.ct=self.ct+steps
            return self.h[a] 
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)