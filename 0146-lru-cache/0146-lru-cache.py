class LRUCache:
# so to summarize i use a ordereddict that maintains the O(1) lookup can update to either side using built in functions in O(1) time. and so basically anything that has been touched move to the end of the dict and whenever i add something add it to the end which means the most recently touched and then pop the item at the beginninng of the list which is the least used. 
    def __init__(self, capacity: int):
        self.cache = OrderedDict()
        self.cap = capacity
        

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key) # move to the most recently used section
        return self.cache[key] # return the value at that key

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value 

        if len(self.cache) > self.cap:
            self.cache.popitem(last = False)
    

        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)