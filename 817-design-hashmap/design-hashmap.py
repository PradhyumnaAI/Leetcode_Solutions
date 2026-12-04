class MyHashMap:
    def __init__(self,capacity = 1009):
        self.capacity = capacity
        self.buckets = [[] for item in range (self.capacity) ]
    def put(self, key: int, value: int) -> None:
        index = hash(key) % self.capacity
        bucket = self.buckets[index]
        for pair in bucket :
            if pair [0] == key:
                pair[1] = value
                return 
        bucket.append([key,value])

    def get(self, key: int) -> int:
        index = hash(key) % self.capacity
        bucket = self.buckets[index]
        for pair in bucket:
            if pair[0] == key:
                return pair[1]
        return -1
    def remove(self, key: int) -> None:
        index = hash(key) % self.capacity
        bucket = self.buckets[index]
        for idx, pair in enumerate (bucket):
            if pair[0] == key:
                bucket.pop(idx)
                return 
        


        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)