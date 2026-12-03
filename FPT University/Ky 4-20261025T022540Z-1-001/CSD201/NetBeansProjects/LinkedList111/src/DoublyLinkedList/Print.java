/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package DoublyLinkedList;

/**
 *
 * @author d2gia
 */
public class Print {
    public static void main(String[] args){
        MyLinkedList list = new MyLinkedList();
        list.addTail(1);
        list.addTail(10);
        list.addTail(90); 
        list.addAfter(1,7);  
        list.addAfter(90,96);
        list.addBefore(10, 89);
        list.addBefore(90, 100);
        list.addBefore(1, 4);
        list.addBefore(2000, 5);
        list.deleteHead();
        list.deleteHead();
        list.deleteTail();
        list.deleteMiddle(10);
        list.deleteMiddle(89);
        list.deleteMiddle(100);
        list.print();
        System.out.println("Reverse:");
        list.printReverse();
    }
}

