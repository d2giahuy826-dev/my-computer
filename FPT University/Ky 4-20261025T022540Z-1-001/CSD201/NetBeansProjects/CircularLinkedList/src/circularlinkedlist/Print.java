/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Main.java to edit this template
 */
package circularlinkedlist;

/**
 *
 * @author d2gia
 */
public class Print {

    /**
     * @param args the command line arguments
     */
    public static void main(String[] args) {
        CircularLinkedList l = new CircularLinkedList();
        
        l.addTail(2);
        l.addTail(3);
        l.addTail(6);
        l.addHead(5);
        l.addHead(9);
        l.addHead(15);
        l.addAfter(6,10);
        l.addAfter(10,11);
        l.addAfter(20,10);
        l.addBefore(15, 1000);
        l.addBefore(23, 20);
        l.deleteHead();
        l.deleteTail();
        l.deleteNode(9);
        l.deleteNode(2);
        l.deleteNode(170);
        l.traverse();

    }

}
