class Solution:
    def checkTwoChessboards(self, coordinate1: str, coordinate2: str) -> bool:
        cola=coordinate1[0]
        colb=coordinate2[0]
        dc=abs(ord(cola)-ord(colb))
        ra=coordinate1[1]
        rb=coordinate2[1]
        dr=abs(int(ra)-int(rb))
        if (dr+dc)%2==0:
            return True
        return False

        
