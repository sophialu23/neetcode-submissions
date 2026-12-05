class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity 
        # to ensure O(1) lookup we implement a hashmap 
        # {} and an ordered dict are the same thing except an OrdereDict preserves insertion order 
        # it also has an additional function where you can do the cache.popitem(last=false) and pop the first item 
        # or cache.popitem() and this will pop the last recently used item 
        self.cache = OrderedDict()

    def get(self, key: int) -> int:
        # note: OrderedDict also has a method called move_to_end which reinserts the key to the last value 
        if key in self.cache: 
            self.cache.move_to_end(key)
            return self.cache[key]
        else: 
            return -1 

    def put(self, key: int, value: int) -> None:
        if key in self.cache: 
            self.cache[key] = value 
            self.cache.move_to_end(key)
        else:  
            # we have to add the key first before we check if its greater than capacity
            self.cache[key] = value
            if len(self.cache) > self.capacity: 
                self.cache.popitem(last=False) # remove the least recently used 

