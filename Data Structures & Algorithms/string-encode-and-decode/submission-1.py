class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            encoded += s
            encoded += "ㄅ"

        return encoded

    def decode(self, s: str) -> List[str]:
        s = s.split("ㄅ")
        s.pop()

        return s