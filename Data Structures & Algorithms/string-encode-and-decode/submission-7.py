class Solution:
    sep = "%mango%"

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""

        for string in strs:
            encoded_string += string + self.sep
        
        return encoded_string
    
    def decode(self, s: str) -> List[str]:
        decoded_strs = s.split(self.sep)[:-1]

        return decoded_strs
