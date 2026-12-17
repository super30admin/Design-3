import java.util.HashMap;
import java.util.Map;

// LeetCode 146: LRU Cache
// HashMap + doubly linked list with dummy head/tail.
// Time: O(1) for get and put, Space: O(capacity)
class LRUCache {

    private class Node {
        int key, value;
        Node prev, next;

       public Node(int key, int value) {
            this.key = key;
            this.value = value;
        }
    }
HashMap<Integer,Node> map;
private int  capacity;
private Node head;
private Node tail;

public LRUCache(int capacity){
        this.capacity = capacity;
        this.map = new HashMap<>();
        this.head = new Node(-1, -1);
        this.tail = new Node(-1, -1);
        this.head.next =  this.tail;
        this.tail.prev = this.head;
}


public int get(int key){

    if(!map.containsKey(key)){
        return -1;
    }
    Node node =  map.get(key);
    removeNode(node);
    addToHead(node);
return node.value;
}

public void put(int key,int value){

if(map.containsKey(key)){
Node node = map.get(key);
node.value = value;
removeNode(node);
addToHead(node);
}
else{

    if(map.size() == capacity){

        Node tailPrev = tail.prev;
        removeNode(tailPrev);
        map.remove(tailPrev);
}

Node freshNode =  new Node(key, value);
map.put(key, freshNode);
addToHead(freshNode);
}

}

public void removeNode(Node node){
node.next.prev =  node.prev;
node.prev.next =node.next;

}

public void addToHead(Node node){
node.next = head.next;
node.next.prev =node;
node.prev = head;
head.next =node;

}

    
}
