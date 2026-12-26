class TimeMap:

    def __init__(self):
        self.hMap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hMap.setdefault(key, []).append((value, timestamp))


    def get(self, key: str, timestamp: int) -> str:
        arr = self.hMap.get(key, [])
        res= ""
        l = 0
        r = len(arr) - 1

        while l<=r:
            m = l + (r-l)//2

            time = arr[m][1]
            
            if time <= timestamp:
                res = arr[m][0]
                l = m+1
            else:
                r = m-1
        
        return res

