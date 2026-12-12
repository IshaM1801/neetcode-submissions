class LRUCache:
    dictionary={}
    second=0
    c=0
    

    def __init__(self, capacity: int):
        self.second=0
        self.dictionary={}
        self.c=capacity
        

    def get(self, key: int) -> int:
        self.second+=1
        if key in self.dictionary:
            self.dictionary[key][1]=self.second
           
            return self.dictionary[key][0]
        else:
            
            return -1
        
        

    def put(self, key: int, value: int) -> None:
        self.second+=1
        l=len(self.dictionary)

        if key in self.dictionary:
            
            self.dictionary[key][0]=value
            self.dictionary[key][1]=self.second
        else:
            
            if l>=self.c:
                minimum=3001
                ke=-1
                for k,v in self.dictionary.items():
                    if v[1]<minimum:
                        ke=k
                        minimum=v[1]
               
                del self.dictionary[ke]
            self.dictionary[key]=[value,self.second]
        
        
