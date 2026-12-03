/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package graph1;

import java.util.*;

/**
 *
 * @author d2gia
 */
public class MyGraph {

    public static final int INF = Integer.MAX_VALUE / 2;

    private final int n;
    private final Node[] nodes;
    private final List<Node.Edge> edgeList = new ArrayList<>();

    public MyGraph(String... labels) {
        this.n = labels.length;
        this.nodes = new Node[n];
        for (int i = 0; i < n; i++) {
            nodes[i] = new Node(i, labels[i]);
        }
    }

    public int size() {
        return n;
    }

    public Node getNode(int id) {
        return nodes[id];
    }

    public void addEdge(int u, int v, int w) {
        nodes[u].edges.add(new Node.Edge(u, v, w));
        nodes[v].edges.add(new Node.Edge(u, v, w));
        edgeList.add(new Node.Edge(u, v, w));

    }

    public List<Integer> bfs(int start) {
        List<Integer> order = new ArrayList<>();
        boolean[] visited = new boolean[n];
        Queue<Integer> queue = new LinkedList<>();

        visited[start] = true;
        queue.add(start);
        while (!queue.isEmpty()) {
            int u = queue.poll();
            order.add(u);
            for (Node.Edge e : nodes[u].edges) {
                if (!visited[e.to]) {
                    visited[e.to] = true;
                    queue.add(e.to);
                }
            }
        }
        return order;
    }

    public List<Integer> dfs(int start) {
        List<Integer> order = new ArrayList<>();
        dfsVisit(start, new boolean[n], order);
        return order;
    }

    private void dfsVisit(int u, boolean[] visited, List<Integer> order) {
        visited[u] = true;
        order.add(u);
        for (Node.Edge e : nodes[u].edges) {
            if (!visited[e.to]) {
                dfsVisit(e.to, visited, order);

            }
        }
    }

    public List<Node.Edge> prim(int start) {
        List<Node.Edge> mst = new ArrayList<>();
        boolean[] inMst = new boolean[n];
        PriorityQueue<Node.Edge> pq = new PriorityQueue<>(Comparator.comparingInt(e -> e.weight));

        inMst[start] = true;
        pq.addAll(nodes[start].edges);

        while (!pq.isEmpty() && mst.size() < n - 1) {
            Node.Edge e = pq.poll();
            if (inMst[e.to]) {
                continue;
            }
            inMst[e.to] = true;
            mst.add(e);
            for (Node.Edge next : nodes[e.to].edges) {
                if (!inMst[next.to]) {
                    pq.add(next);
                }
            }
        }
        return mst;
    }

    private static class DisjoinSet {

        private final int[] parent;
        private final int[] rank;

        DisjoinSet(int n) {
            parent = new int[n];
            rank = new int[n];
            for (int i = 0; i < n; i++) {
                parent[i] = i;
            }

        }

        int find(int x) {
            if (parent[x] != x) {
                parent[x] = find(parent[x]);
            }
            return parent[x];
        }

        boolean union(int a, int b) {
            int ra = find(a), rb = find(b);
            if (ra == rb) {
                return false;
            }
            if (rank[ra] < rank[rb]) {
                parent[ra] = rb;
            } else if (rank[ra] > rank[rb]) {
                parent[rb] = ra;
            } else {
                parent[rb] = ra;
                rank[ra]++;
            }
            return true;
        }
    }

    public List<Node.Edge> kruskal() {
        List<Node.Edge> sorted = new ArrayList<>(edgeList);
        sorted.sort(Comparator.comparingInt(e -> e.weight));

        DisjoinSet ds = new DisjoinSet(n);
        List<Node.Edge> mst = new ArrayList<>();
        for (Node.Edge e : sorted) {
            if (ds.union(e.from, e.to)) {
                mst.add(e);
                if (mst.size() == n - 1) {
                    break;
                }
            }
        }
        return mst;

    }

    public int[][] dijkstra(int src) {
        int[] dist = new int[n];
        int[] prev = new int[n];
        Arrays.fill(dist, INF);
        Arrays.fill(prev, -1);
        dist[src] = 0;

        PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> Integer.compare(a[1], b[1]));
        pq.add(new int[]{src, 0});

        while (!pq.isEmpty()) {
            int[] cur = pq.poll();
            int u = cur[0];
            if (cur[1] > dist[u]) {
                continue;
            }
            for (Node.Edge e : nodes[u].edges) {
                int nd = dist[u] + e.weight;
                if (nd < dist[e.to]) {
                    dist[e.to] = nd;
                    prev[e.to] = u;
                    pq.add(new int[]{e.to, nd});
                }
            }
        }

        return new int[][]{dist, prev};
    }
    
    
    public String getPath(int[] prev, int target){
        LinkedList<String> path = new LinkedList<>();
        for (int v = target; v != -1; v = prev[v]){
            path.addFirst(nodes[v].label);
        }
        return String.join("->", path);
        
    }

    public int[][] floydWarshall(){
        int [][] d = new  int [n][n];
        for ( int i = 0; i < n; i++){
            Arrays.fill(d[i], INF);
            d[i][i]= 0;
        }
        for (Node.Edge e : edgeList){
            d[e.from][e.to] = Math.min(d[e.from][e.to], e.weight);
            d[e.to][e.from] = Math.min(d[e.to][e.from], e.weight);
        }
        
        for ( int k = 0; k < n; k++){
            for (int i = 0; i < n; i++){
                for (int j = 0; j < n ; j++){
                    if (d[i][k] + d[k][j] < d[i][j]){
                        d[i][j] = d[i][k] + d[k][j];
                    }
                }
            }
        }
        return d;
    }
    
}
