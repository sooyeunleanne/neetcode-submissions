class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        answer = [0] * len(temperatures)

        prev = float('inf')
        for i, temp in enumerate(temperatures):
            while stack:
                prev = stack[-1]

                if temp > prev[1]:
                    stack.pop()
                    answer[prev[0]] = i - prev[0]
                else:
                    break
            
            stack.append((i, temp))
        
        return answer