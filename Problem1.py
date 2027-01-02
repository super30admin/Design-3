# Time Complexity : Amortized - O(1) for hasNext and next function
# Space Complexity : O(d), max depth of the nested list
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Initiate a stack and append the given list with iterator on it.
#          2. In the hasNext function, get the next element and check if its an integer and return True if it is. Else, append the nested list woth its own iterator to the stack.
#          3. If iterator's next is None, then pop the top element from the stack.


class NestedIterator:
    def __init__(self, nestedList: [NestedInteger]):
        self.stack = [iter(nestedList)]
        self.nextEl = 0
    
    def next(self) -> int:
        return self.nextEl.getInteger()
    
    def hasNext(self) -> bool:
        while self.stack:
            self.nextEl = next(self.stack[-1], None)
            if not self.nextEl:
                self.stack.pop()
            else:
                if self.nextEl.isInteger():
                    return True
                else:
                    self.stack.append(iter(self.nextEl.getList()))
        return False