
import java.io.RandomAccessFile;

public class ShipmentCLL {

    class Node {

        Fruit info;
        Node next;

        Node(Fruit x) {
            info = x;
            next = null;
        }
    }

    Node head;

    public ShipmentCLL() {
        head = null;
    }

    public void addToShipment(Fruit fruit) {
        Node newNode = new Node(fruit);
        if (head == null) {
            head = newNode;
            head.next = head;
            return;
        }
        Node p = head;
        while (p.next != head) {
            p = p.next;
        }
        p.next = newNode;
        newNode.next = head;
    }

    public int countFruits() {
        int count = 0;
        if (head == null) {
            return 0;
        }

        Node p = head;
        do {
            count++;
            p = p.next;
        } while (p != head);
        return count;
    }

    public void removeById(String id) {
        if (head == null) {
            return;
        }

        // Find the last node (the one pointing back to head)
        Node last = head;
        while (last.next != head) {
            last = last.next;
        }

        // Case 1: the node to remove is the head
        if (head.info.fruitId.equals(id)) {
            if (head == last) {      // only one node in the list
                head = null;
            } else {
                head = head.next;
                last.next = head;
            }
            return;
        }
        

        // Case 2: the node to remove is in the middle or at the tail
        Node p = head;
        while (p.next != head) {
            if (p.next.info.fruitId.equals(id)) {
                p.next = p.next.next;   // skip over the node (works for the tail too)
                return;
            }
            p = p.next;
        }

    }

    public void ftraverse(RandomAccessFile f) throws Exception {
        if (head == null) {
            f.writeBytes("Empty\r\n");
            return;
        }
        Node cur = head;
        do {
            f.writeBytes("(" + cur.info.fruitId + "," + cur.info.name + "," + cur.info.quantity + "," + cur.info.price + ")");
            cur = cur.next;
        } while (cur != head);
    }
}
