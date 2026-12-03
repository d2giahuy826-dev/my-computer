/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Main.java to edit this template
 */
package graph1;
import java.util.List;
/**
 *
 * @author d2gia
 */
public class Main {

    /**
     * @param args the command line arguments
     */
    public static void main(String[] args) {
        // TODO code application logic here
        
        MyGraph g = new MyGraph("A","B","C" , "D","E","F","G");
        g.addEdge(0,1,7);
        g.addEdge(0,3,5);
        g.addEdge(1,2,8);
        g.addEdge(1,3,9);
        g.addEdge(1,4,7);
        g.addEdge(2,4,7);
        g.addEdge(3,4,5);
        g.addEdge(3,5,6);
        g.addEdge(4,5,8);
        g.addEdge(4,6,9);
        g.addEdge(5,6,11);
        
        System.out.println("Duyet do thi (xuat phat tu A)");
        System.out.println("BFS: " + orderToString(g, g.bfs(0)));
        System.out.println("DFS: " + orderToString(g, g.dfs(0)));
        
        System.out.println("Cay khung nho nhat");
        System.out.println("Prim (bat dau tu A): ");
        printMst(g, g.prim(0));
        System.out.println("Kruskal ( union-find): ");
        printMst(g, g.kruskal());
        
        System.out.println("Dijkstra ( nguon A) ");
        int[][]res = g.dijkstra(0);
        int[]dist = res[0];
        int[]prev = res[1];
        for (int v = 0; v < g.size(); v++){
            System.out.printf("A -> %s: %-3d | %s%n",
                    g.getNode(v), dist[v], g.getPath(prev, v));
        }
        
        System.out.println("Floyd-warkshall ( mot cap dinh)");
        int [][] d= g.floydWarshall();
        System.out.print("  ");
        for (int j = 0; j < g.size(); j++)
            System.out.printf("%4s", g.getNode(j));
        System.out.println();
        
        for (int i = 0; i < g.size(); i++){
            System.out.printf("%4s", g.getNode(i));
            for ( int j = 0; j < g.size(); j++){
                if (d[i][j] >= MyGraph.INF) 
                    System.out.printf("%4s", "INF" );
                else System.out.printf("%4d", d[i][j]);
            }
            System.out.println();
        }
        
    }
    
    
    
    
    private static String orderToString(MyGraph g, List<Integer> order){
        StringBuilder sb = new StringBuilder();
        for ( int i = 0; i < order.size(); i++){
            if ( i > 0) sb.append("->");
            sb.append(g.getNode(order.get(i)));
        }
        return sb.toString();
    }
    
    private static void printMst (MyGraph g, List<Node.Edge> mst){
        int total = 0;
        for (Node.Edge e :mst){
            System.out.printf(" %s - %s : %d%n", g.getNode(e.from), g.getNode(e.to), e.weight);
            total += e.weight;
        }
        System.out.println("Tong trong so: " + total);
    }
}
