# Time Complexity : O(1) PER OPERATION
# Space Complexity : O(capacity)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Use a doubly linked list to access prev and next nodes.
#          2. When a get request is made, check if the key exists in the map, return -1 if it does not. Else, remove it from its location in the linked list and add it to the front.
#          3. When a put request is made, if key exists, update its new value, then just remove it from its location and add it to the front. If it does not, check the capacity and remove the last node(tail.prev) from the list and then add the new node to the front(head.next).

class ListNode:

    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.map = {}
        self.dummyHead = ListNode(-1,-1)
        self.dummyTail = ListNode(-1,-1)
        self.dummyHead.next = self.dummyTail
        self.dummyTail.prev = self.dummyHead
    
    def add(self, node):
        node.next = self.dummyHead.next
        self.dummyHead.next.prev = node
        self.dummyHead.next = node
        node.prev = self.dummyHead
    
    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        
    
    def get(self, key: int) -> int: #O(1) TIME
        if key not in self.map:
            return -1
        
        self.remove(self.map[key])
        self.add(self.map[key])
        return self.map[key].value

    def put(self, key: int, value: int) -> None: #O(1) TIME
        if key in self.map:
            node = self.map[key]
            node.value = value
            self.remove(node)
            self.add(node)
        else:
            if self.capacity <= len(self.map):
                del self.map[self.dummyTail.prev.key]
                self.remove(self.dummyTail.prev)
            node = ListNode(key, value)
            self.map[key] = node
            self.add(node)
            
            
                


        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)