/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package graph1;
import java.util.ArrayList;
import java.util.List;
  

public class Node {
    
    public static class Edge {
        public final int from;
        public final int to;
        public final int weight;
        
        public Edge(int from, int to, int weight){
            this.from = from;
            this.to = to;
            this.weight = weight;
        }
    }
    
    public final int id;
    public final String label;
    public List<Edge> edges = new ArrayList<>();
    
    public Node(int id, String label){
        this.id =id;
        this.label= label;
    }
    
    @Override
    public String  toString(){
        return label;
    }
}
