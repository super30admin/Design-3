
//Flatten Nested List Operator
// O(1) Amortized Complexity for both hasNext and next methods
//O(d) is the maximum depth of nested list inside stack

/**
 * // This is the interface that allows for creating nested lists.
 * // You should not implement it, or speculate about its implementation
 * public interface NestedInteger {
 *
 *     // @return true if this NestedInteger holds a single integer, rather than a nested list.
 *     public boolean isInteger();
 *
 *     // @return the single integer that this NestedInteger holds, if it holds a single integer
 *     // Return null if this NestedInteger holds a nested list
 *     public Integer getInteger();
 *
 *     // @return the nested list that this NestedInteger holds, if it holds a nested list
 *     // Return empty list if this NestedInteger holds a single integer
 *     public List<NestedInteger> getList();
 * }
 */
public class NestedIterator implements Iterator<Integer> {

    Stack<Iterator<NestedInteger>> st = new Stack<>();
    NestedInteger nextE1;

    public NestedIterator(List<NestedInteger> nestedList) {
       st.push(nestedList.iterator());
        
    }

    @Override
    public Integer next() {
        return nextE1.getInteger();
        
    }

    @Override
    public boolean hasNext() {
        while(!st.isEmpty()){
            if(!st.peek().hasNext()){
                st.pop();
                this.nextE1 = null;
            } else {
                this.nextE1 = st.peek().next();
                if(this.nextE1.isInteger()){
                    return true;
                } else {
                    st.push(this.nextE1.getList().iterator());
                }
            }
        }
        return false;
    }
}

/**
 * Your NestedIterator object will be instantiated and called as such:
 * NestedIterator i = new NestedIterator(nestedList);
 * while (i.hasNext()) v[f()] = i.next();
 */
