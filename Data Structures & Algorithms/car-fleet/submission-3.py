class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        n = len(position)
        pairs = []
        stack = []
        
        for i in range(0, n):
            pairs.append([position[i], speed[i]])
        
        pairs.sort(key=lambda pair: pair[0], reverse=True)
        
        for i in range(0, n):
            arr = pairs[i]
            time = (target - arr[0])/arr[1]
            # print(arr, time)
            if len(stack) > 0 and time <= stack[-1]:
                val = stack.pop()
                stack.append(max(val, time))
            else:
                stack.append(time)

        # print(stack)
        return len(stack)