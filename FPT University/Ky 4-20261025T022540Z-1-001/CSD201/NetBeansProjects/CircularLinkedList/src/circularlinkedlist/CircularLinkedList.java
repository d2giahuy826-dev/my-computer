/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package circularlinkedlist;

/**
 *
 * @author d2gia
 */
public class CircularLinkedList {

    Node head;
    Node tail;

    public CircularLinkedList() {
        head = null;
        tail = null;
    }

    public void addHead(int x) {
        Node q = new Node(x);
        if (head == null) {
            head = q;
            tail = q;
            tail.next = head;
        } else {
            q.next = head;
            head = q;
            tail.next = head;
        }
    }

    public void addTail(int x) {
        Node q = new Node(x);
        if (head == null) {
            head = q;
            tail = q;

            tail.next = head;
        } else {
            q.next = head;
            tail.next = q;
            tail = q;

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

    public void addAfter(int x, int y) {
        if (head == null){
            return;
        }
        Node p = head;
        do {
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
        }while (p != head);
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
        do {
            if (p.next.data == x) {
                Node q = new Node(y);
                q.next = p.next;
                p.next = q;
                return;
            }
            p = p.next;
        }while (p != tail);
    }

    public void deleteHead() {
        if (head == null) {
            return;
        }
        if (head == tail){
            head = null;
            tail = null;
            return;
        }
        head = head.next;
        tail.next = head;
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
        p.next = head;
        tail = p;
    }

    public void deleteNode(int x) {
        if (head == null) {
            return;
        }
        if (head.data == x) {
            deleteHead();
            return;
        }
        Node p = head;
       do {
            if (p.next.data == x) {
                if (p.next == tail) {
                    deleteTail();
                } else {
                    p.next = p.next.next;
                }
                return;
            }
            p = p.next;
        }while (p != head);

    }

    public void traverse() {
        if (head == null){
            System.out.println("List is empty");
            return;
        }
        
        Node p = head;
        do  {
            System.out.println(p.data + " ");
            p = p.next;
        }
        while (p != head);
        System.out.println();
    }
}
