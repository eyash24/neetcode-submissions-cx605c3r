import heapq as hq

class TimeMap:

    def __init__(self):
        self.string_dict = dict()
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        
        temp_li = self.string_dict.get(key, []) +[[timestamp, value]]
        temp_li.sort()
        self.string_dict[key] = temp_li

    def get(self, key: str, timestamp: int) -> str:

        arr = self.string_dict.get(key, [])
        l, r = 0, len(arr) - 1
        while l <= r:
            m = (r + l) // 2
            if arr[m][0] == timestamp:
                return arr[m][1]
            elif arr[m][0] > timestamp:
                r = m -1
            else:
                l = m + 1
        
        if r >= 0:
            return arr[r][1]
        else:
            return ''
        
        
        


        
