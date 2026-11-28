class Solution:

    def encode(self, strs: List[str]) -> str:
        # idea:
        # (len s1)s1(len s2)s2...(len sN)sN
        out = ""
        for s in strs:
            out += (str(len(s))+"e"+s)
        return out

    def getCurrLen(self, currLenIdxStart: int, s: str) -> (int, int):
        # format n1n2n3...nN...
        # assumes this is well formatted
        out = ""
        for c in s[currLenIdxStart:]:
            if c == 'e':
                break
            out += c
        return (int(out), len(out) + currLenIdxStart)
        # 0 <- start
        # 10e
        # 012
        # 2 + 0 = 2 + 1 would be start of string

    def decode(self, s: str) -> List[str]:
        out = []
        currLenIdxStart = 0
        while currLenIdxStart < len(s):
            currLen, currLenIdxEnd =  self.getCurrLen(currLenIdxStart, s)
            out.append(s[currLenIdxEnd+1:currLenIdxEnd+currLen+1])
            currLenIdxStart = currLenIdxEnd + currLen + 1
            # eABC4
            # 01234
        return out

