/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package node;

/**
 *
 * @author d2gia
 */
public class MyLinkedList {

    Node head;
    Node tail;

    public MyLinkedList() {
        head = null;
        tail = null;
    }

    public void addTail(int x) {
        Node q = new Node(x);
        if (head == null) {
            head = q;
            tail = q;
        } else {
            tail.next = q;
            tail = q;
        }
    }

    public void addHead(int x) {
        Node q = new Node(x);
        if (head == null) {
            head = q;
            tail = q;
        } else {
            q.next = head;
            head = q;
        }
    }

    public boolean isExist(int x) {
        Node p = head;
        while (p != null) {
            if (p.data == x) {
                return true;
            }
            p = p.next;
        }
        return false;
    }

    //public boolean isExist(int x){
    // Node p = head;
    // while (p != null){
    // if (p.data == x) {
    //  return true;
    // }
    // p = p.next;
    // }
    //  return false;
    // }
    public void addAfter(int x, int y) {
        Node p = head;
        while (p != null) {
            if (p.data == x) {
                Node q = new Node(y);
                q.next = p.next;
                p.next = q;
                if (p == tail) {
                    tail = q;
                }
                return;
            }
            p = p.next;
        }
    }

    public void addBefore(int x, int y) {
        if (head == null) {
            return;
        }
        if (head.data == x) {
            addHead(y);
            return;
        }
        Node p = head;
        while (p.next != null) {
            if (p.next.data == x) {
                Node q = new Node(y);
                q.next = p.next;
                p.next = q;
                return;
            }
            p = p.next;
        }
    }

    public void deleteHead() {
        if (head == null) {
            return;
        }
        head = head.next;
        if (head == null) {
            tail = null;
        }
    }

    public void deleteTail() {
        if (head == null) {
            return;
        }
        if (head == tail) {
            head = null;
            tail = null;
            return;
        }
        Node p = head;
        while (p.next != tail) {
            p = p.next;
        }
        p.next = null;
        tail = p;
    }

    public void deleteMiddle(int x) {
        if (head == null) {
            return;
        }
        if (head.data == x) {
            deleteHead();
            return;
        }
        Node p = head;
        while (p.next != null) {
            if (p.next.data == x) {
                if (p.next == tail) {
                    deleteTail();
                } else {
                    p.next = p.next.next;
                }
                return;
            }
            p = p.next;
        }

    }

    public void print() {
        Node p = head;
        while (p != null) {
            System.out.println(p.data);
            p = p.next;
        }
    }
}
