class TimeMap:
    dictionary={}

    def __init__(self):
        self.dictionary={}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        found=0
        if key not in self.dictionary:
            self.dictionary[key]=[]
            self.dictionary[key].append([value,timestamp])
        
        else:
            
            for i in self.dictionary[key]:
               
                if i[1]==timestamp:
                    i[0]=value
                    found=1
            
            if found==0:
                self.dictionary[key].append([value,timestamp])
        
    

    def get(self, key: str, timestamp: int) -> str:
        if key in self.dictionary:
            ts=-1
            value=""
            left=0
            answer=3001
            arr=self.dictionary[key]
            arr.sort
            right=len(arr)-1
            while left <= right:
                mid = left + (right - left) // 2

                if self.dictionary[key][mid][1] <= timestamp:
                    answer = self.dictionary[key][mid][0]
                    left = mid + 1
                else:
                    right = mid - 1
            if answer!=3001:
                return answer
            
            
                
                
                
            
            else:
                return ""
        return ""
        
