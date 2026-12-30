#Problem 2

# We store each key’s node in a map so we can find it instantly.
# We use a doubly linked list to track usage order, moving items to the front when used.
# When we're full, we throw out the least-used item from the back of the list.

#T: O(1) for both get and put
#S: O(capacity) for storing up to capacity items in map and linked list


class LRUCache:

    class Node:
        def __init__(self, key, value):
            self.key = key
            self.value = value
            self.prev = None
            self.next = None

    def __init__(self, capacity: int):
        self.hmap = {}
        self.capacity = capacity
        self.head = self.Node(-1, -1)
        self.tail = self.Node(-1, -1)
        self.head.next = self.tail
        self.tail.prev = self.head

    def removeNode(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        node.prev = None
        node.next = None

    def addToHead(self, node):
        node.prev = self.head
        node.next = self.head.next
        node.next.prev = node
        self.head.next = node

    def get(self, key: int) -> int:
        if key not in self.hmap:
            return -1
        node = self.hmap[key]
        self.removeNode(node)
        self.addToHead(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        if key in self.hmap:
            node = self.hmap[key]
            node.value = value
            self.removeNode(node)
            self.addToHead(node)

        else:
            if len(self.hmap) == self.capacity:
                lastNode = self.tail.prev
                self.removeNode(lastNode)
                del self.hmap[lastNode.key]
            newNode = self.Node(key, value)
            self.addToHead(newNode)
            self.hmap[key] = newNode


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)