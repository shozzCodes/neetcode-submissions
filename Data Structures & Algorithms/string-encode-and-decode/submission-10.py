class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return "shozab"
        enc_str = "\n".join(strs)
        return enc_str
        
    def decode(self, s: str) -> List[str]:
        if s == "shozab":
            return []
        ans = s.split("\n")
        return ans

