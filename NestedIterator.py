class NestedIterator:
    def __init__(self, nestedList: [NestedInteger]):
        self.stack = nestedList[::-1]

    def hasNext(self) -> bool:
        while self.stack:
            top = self.stack[-1]

            if top.isInteger():
                return True

            self.stack.pop()

            # Add nested elements in reverse order
            for item in reversed(top.getList()):
                self.stack.append(item)

        return False

    def next(self) -> int:
        self.hasNext()
        return self.stack.pop().getInteger()

# Time Complexity:
# hasNext: O(N) amortized across all calls
# next: O(1) amortized, excluding the hasNext() work

# Space Complexity: O(N)