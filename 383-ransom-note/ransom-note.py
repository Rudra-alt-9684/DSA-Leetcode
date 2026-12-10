
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        f1 = {}
        f2 = {}

        for i in ransomNote:
            if i in f1:
                f1[i] += 1
            else:
                f1[i] = 1

        for i in magazine:
            if i in f2:
                f2[i] += 1
            else:
                f2[i] = 1

        for key, value in f1.items():
            if key not in f2 or f2[key] < value:
                return False

        return True
