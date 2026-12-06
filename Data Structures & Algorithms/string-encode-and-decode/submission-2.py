class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for i in strs:
            encoded_string += i
            encoded_string += "\r"
        return encoded_string
    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        decoded_str = ""
        for i in s:
            if i != "\r":
                decoded_str += i
            else:
                decoded_strs.append(decoded_str)
                decoded_str = ""
        return decoded_strs