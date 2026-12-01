class Solution:
    def garbageCollection(self, garbage: list[str], travel: list[int]) -> int:
        g,p,m=0,0,0
        i1,i2,i3=0,0,0
        d=0
        dict1={0:0}
        for i in range(len(travel)):
            d+=1
            dict1[d]=travel[i]
        for i in range(len(garbage)):
            for j in range(len(garbage[i])):
                if garbage[i][j]=='G':
                    g+=1
                    i1=i
                elif garbage[i][j]=='P':
                    p+=1
                    i2=i
                else:
                    m+=1
                    i3=i
        s1,s2,s3=0,0,0
        for i in dict1:
            if i!=i1:
                s1+=dict1[i]
            else:
                s1+=dict1[i]
                break
        for i in dict1:
            if i!=i2:
                s2+=dict1[i]
            else:
                s2+=dict1[i]
                break
        for i in dict1:
            if i!=i3:
                s3+=dict1[i]
            else:
                s3+=dict1[i]
                break
        return g+s1+p+s2+m+s3
