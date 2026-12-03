/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package trees;

import java.util.Queue;
import java.util.LinkedList;

/**
 *
 * @author d2gia
 */
public class Tree {

    Node root;

    public Tree() {
        this.root = null;
    }

    public Node add(Node root, int data) {
        if (root == null) {
            return new Node(data);
        }
        if (data < root.data) {
            root.left = this.add(root.left, data);
        } else if (data > root.data) {
            root.right = this.add(root.right, data);
        }
        return root;
    }

    public void add(int data) {
        this.root = this.add(this.root, data);
    }

    public int height(Node root) {
        if (root == null) {
            return 0;
        }
        int leftHeight = this.height(root.left);
        int rightHeight = this.height(root.right);
        return Math.max(leftHeight, rightHeight) + 1;

    }

    public int countNodes(Node root) {
        if (root == null) {
            return 0;

        }
        return 1
                + this.countNodes(root.left) + this.countNodes(root.right);
    }

    public void LNR(Node root) {
        if (root == null) {
            return;
        }

        this.LNR(root.left);
        System.out.print(root.data + " ");
        this.LNR(root.right);
    }

    public void BFS(Node root) {
        if (root == null) {
            return;
        }
        Queue<Node> q = new LinkedList<>();
        q.add(root);
        while (!q.isEmpty()) {
            Node p = q.remove();
            System.out.print(p.data + " ");
            if (p.left != null) {
                q.add(p.left);
            }
            if (p.right != null) {
                q.add(p.right);
            }
        }
    }

    public void LRN(Node root) {
        if (root == null) {
            return;
        }
        this.LRN(root.left);
        this.LRN(root.right);
        System.out.print(root.data + " ");
    }

    public void DFS(Node root) {
        if (root == null) {
            return;
        }
        System.out.print(root.data + " ");
        this.DFS(root.left);
        this.DFS(root.right);
    }
    
    public Node delete(Node root, int data){
        if (root == null){
            return null;
        }
        if (data <root.data){
            root.left = this.delete(root.left , data);
        }
        else if (data > root.data){
            root.right = this.delete(root.left, data);
        }
        
        else {
            if (root.left == null && root.right == null){
            return null;
        }
            if ( root.left == null ){
                return root.right;
            }
            if ( root.right == null ){
                return root.left;
        }
            Node temp = root.right;
            while ( temp.left != null){
                temp = temp.left;
            }
            root.data = temp.data;
            root.right = this.delete(root.right, temp.data);
        }
            return root;
    }
    
    public void delete(int data){
        this.root = this.delete(this.root, data);
    }
    
    
    public Node deleteByMergingLeft(Node root, int x){
        if (root == null){
            return null;
        }
        if ( x < root.data){
            root.left = deleteByMergingLeft(root.left, x);
            return root;
        }
        if ( x> root.data){
            root.right = deleteByMergingLeft(root.right, x);
            return root;
        }
        
        if (root.left == null && root.right == null){
            return null;
        }
        if(root.left == null ){
            return root.right;
        }
        if ( root.right == null){
            return root.left;
        }
        
        Node left = root.left;
        Node right = root.right;
        Node maxLeft = left;
        
        while(maxLeft.right != null){
            maxLeft = maxLeft.right; 
        }
        maxLeft.right = right;
        return left;
    }
    
    
    
    
    
    
    public Node deleteByMergingRight(Node root, int x){
        if (root == null){
            return null;
        }
        if ( x < root.data){
            root.left = deleteByMergingRight(root.left, x);
            return root;
        }
        if ( x> root.data){
            root.right = deleteByMergingRight(root.right, x);
            return root;
        }
        
        if (root.left == null && root.right == null){
            return null;
        }
        if(root.left == null ){
            return root.right;
        }
        if ( root.right == null){
            return root.left;
        }
        
        Node left = root.left;
        Node right = root.right;
        Node minRight = left;
        
        while(minRight.left != null){
            minRight = minRight.left;
        }
        minRight.left = left;
        return right;
    }

    public void print(Node root) {
        if (root == null) {
            return;
        }

        this.print(root.left);
        System.out.print(root.data + " ");
        this.print(root.right);
    }
}
