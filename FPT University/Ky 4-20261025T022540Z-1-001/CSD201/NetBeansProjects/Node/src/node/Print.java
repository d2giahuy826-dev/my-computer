/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package node;

/**
 *
 * @author d2gia
 */
public class Print {

    public static void main(String[] args) {

        System.out.println("Stack");
        MyStack s = new MyStack();
        s.push(2);
        s.push(3);
        s.push(5);
        s.print();
        System.out.println("Size: " + s.size());
        System.out.println("Peak: " + s.peek());
        System.out.println("Pop: " + s.pop());
        System.out.println("After:");
        s.print();
        System.out.println("Size: " + s.size());

        System.out.println("Queue");
        MyQueue q = new MyQueue();
        q.enqueue(3);
        q.enqueue(9);
        q.enqueue(8);
        q.print();
        System.out.println("Size: " + q.size());
        System.out.println("Peak: " + q.peek());
        System.out.println("Pop: " + q.dequeue());
        System.out.println("After:");
        s.print();
        System.out.println("Size: " + q.size());
    }
}
