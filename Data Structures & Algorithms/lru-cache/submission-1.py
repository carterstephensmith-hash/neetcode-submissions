class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None
class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}
        
        self.l = Node(0,0)
        self.n = Node(0,0)
        self.l.next = self.n
        self.n.prev = self.l
    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            temp = node.prev
            temp2 = node.next
            temp.next = temp2
            temp2.prev = temp
            temp3 = self.n.prev
            temp3.next = node
            node.prev = temp3
            node.next = self.n
            self.n.prev = node
            return self.cache[key].val
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:            
            old = self.cache[key]
            old.prev.next = old.next      
            old.next.prev = old.prev
        node = Node(key,value)
        self.cache[key] = node
        
        last = self.n.prev
        
        node.prev = last
        last.next = node
        node.next = self.n
        self.n.prev = node
        if len(self.cache) > self.cap:
            oldest = self.l.next
            temp = self.l.next.next
            self.l.next = temp
            temp.prev=self.l
            del[self.cache[oldest.key]]
            
