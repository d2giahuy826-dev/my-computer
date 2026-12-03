/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Main.java to edit this template
 */
package trees;

/**
 *
 * @author d2gia
 */
public class Main {

    /**
     * @param args the command line arguments
     */
    public static void main(String[] args) {
        Tree tree1 = new Tree();
        int[] a = {140, 2, 5, 7, 9, 100, 99 , 6 , 8 , 101 , 1001};
        for (int x : a) {
            tree1.root = tree1.add(tree1.root, x);
        }

        System.out.print("DeleteByMergingLeft ");

        tree1.root = tree1.deleteByMergingLeft(tree1.root, 9);
        System.out.print("\nLNR: ");
        tree1.LNR(tree1.root);
        System.out.print("\nBFS: ");
        tree1.BFS(tree1.root);
        System.out.print("\nHeight: " + tree1.height(tree1.root));

        Tree tree2 = new Tree();
        int[] b = {140, 2, 5, 7, 9, 100, 99 , 6 , 8 , 101 , 1001};

        for (int x : b) {
            tree2.root = tree2.add(tree2.root, x);
        }
        System.out.print("\nDeleteByMergingRight ");

        tree2.root = tree2.deleteByMergingRight(tree2.root, 9);
        System.out.print("\nLNR: ");
        tree2.LNR(tree2.root);
        System.out.print("\nBFS: ");
        tree2.BFS(tree2.root);
        System.out.print("\nHeight: " + tree2.height(tree2.root));

    }

}
