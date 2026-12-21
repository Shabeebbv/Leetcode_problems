class Solution:
    def reverseWords(self, s: str) -> str:
        x=''
        w=s.split()
        y=w.reverse()
        for i in w:
            # if i.type()=='str':
                x+=i+' '
        return x.strip()