class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        five=[]
        ten=[]
        for i in bills:
            if i==10:
                ten.append(i)
                if five:
                    five.pop()
                else:
                    return False
            elif i==5:
                five.append(i)
            
                continue
            elif i==20:
                if ten:
                    ten.pop()
                    if five:
                        five.pop()
                    else:
                        return False
                

                elif len(five)>=3:
                    for i in range(3):
                        five.pop()
                elif len(five)<3:
                    return False
        return True
        