/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package node;

/**
 *
 * @author d2gia
 */
public class MyStack {

    MyLinkedList list;
    int size;

    public MyStack() {
        list = new MyLinkedList();
    }

    public void push(int x) {
        list.addHead(x);
        size++;
    }

    public int pop() {
        if (list.head == null) {
            return -1;
        }

        int x = list.head.data;
        list.deleteHead();
        size--;
        return x;
    }

    public int peek() {
        if (list.head == null) {
            return -1;
        }
        return list.head.data;
    }

    public boolean isEmpty() {
        return size == 0;
    }
    
    public int size(){
        return size;
    }
    public void print() {
        list.print();
    }
}
