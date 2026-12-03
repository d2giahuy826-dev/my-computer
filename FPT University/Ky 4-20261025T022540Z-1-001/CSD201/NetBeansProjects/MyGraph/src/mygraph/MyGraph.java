package mygraph;

import java.util.*;


/**
 * Đồ thị vô hướng có trọng số, đỉnh đánh số từ 0 đến n-1.
 * Cài đặt: BFS, DFS, Prim, Kruskal (Union-Find), Dijkstra, Floyd-Warshall.
 */
public class MyGraph {
    public static final int INF = Integer.MAX_VALUE / 2;

    // Cạnh (u - v) có trọng số w
    static class Edge {
        int u, v, w;

        Edge(int u, int v, int w) {
            this.u = u;
            this.v = v;
            this.w = w;
        }

        @Override
        public String toString() {
            return "(" + u + "-" + v + ", w=" + w + ")";
        }
    }

    // Disjoint Set / Union-Find cho Kruskal
    static class DisjointSet {
        int[] parent, rank;

        DisjointSet(int n) {
            parent = new int[n];
            rank = new int[n];
            for (int i = 0; i < n; i++) parent[i] = i;
        }

        int find(int x) {
            if (parent[x] != x) parent[x] = find(parent[x]); // nén đường đi
            return parent[x];
        }

        boolean union(int a, int b) {
            int ra = find(a), rb = find(b);
            if (ra == rb) return false;
            if (rank[ra] < rank[rb]) {
                int t = ra;
                ra = rb;
                rb = t;
            }
            parent[rb] = ra;
            if (rank[ra] == rank[rb]) rank[ra]++;
            return true;
        }
    }

    private final int n;
    private final List<Edge> edges = new ArrayList<>();
    private final List<List<int[]>> adj = new ArrayList<>(); // {đỉnh kề, trọng số}

    public MyGraph(int n) {
        this.n = n;
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
    }

    public void addEdge(int u, int v, int w) {
        edges.add(new Edge(u, v, w));
        adj.get(u).add(new int[]{v, w});
        adj.get(v).add(new int[]{u, w});
    }

    /** Sắp xếp danh sách kề theo số đỉnh để kết quả duyệt ổn định. */
    public void sortAdjacency() {
        for (List<int[]> list : adj) list.sort(Comparator.comparingInt(a -> a[0]));
    }

    public void printGraph() {
        for (int u = 0; u < n; u++) {
            StringBuilder sb = new StringBuilder(u + ": ");
            for (int[] e : adj.get(u)) sb.append("(").append(e[0]).append(", w=").append(e[1]).append(") ");
            System.out.println(sb);
        }
    }

    // ------------------------------------------------------------ BFS (Queue)
    public void bfs(int start) {
        boolean[] visited = new boolean[n];
        Queue<Integer> queue = new LinkedList<>();
        visited[start] = true;
        queue.add(start);
        StringBuilder sb = new StringBuilder();
        while (!queue.isEmpty()) {
            int u = queue.poll();
            sb.append(u).append(" ");
            for (int[] e : adj.get(u)) {
                if (!visited[e[0]]) {
                    visited[e[0]] = true;
                    queue.add(e[0]);
                }
            }
        }
        System.out.println("BFS (Queue)  : " + sb.toString().trim());
    }

    // ------------------------------------------------------------ DFS (Đệ quy)
    public void dfs(int start) {
        boolean[] visited = new boolean[n];
        StringBuilder sb = new StringBuilder();
        dfsRecursive(start, visited, sb);
        System.out.println("DFS (Đệ quy) : " + sb.toString().trim());
    }

    private void dfsRecursive(int u, boolean[] visited, StringBuilder sb) {
        visited[u] = true;
        sb.append(u).append(" ");
        for (int[] e : adj.get(u)) {
            if (!visited[e[0]]) dfsRecursive(e[0], visited, sb);
        }
    }

    // ------------------------------------------------------------ Prim
    public void prim(int start) {
        boolean[] inTree = new boolean[n];
        // {trọng số, đỉnh, đỉnh cha}
        PriorityQueue<int[]> pq = new PriorityQueue<>(Comparator.comparingInt(a -> a[0]));
        pq.add(new int[]{0, start, -1});
        List<Edge> mst = new ArrayList<>();
        int total = 0;
        while (!pq.isEmpty()) {
            int[] cur = pq.poll();
            int w = cur[0], u = cur[1], parent = cur[2];
            if (inTree[u]) continue;
            inTree[u] = true;
            if (parent != -1) {
                mst.add(new Edge(parent, u, w));
                total += w;
            }
            for (int[] e : adj.get(u)) {
                if (!inTree[e[0]]) pq.add(new int[]{e[1], e[0], u});
            }
        }
        System.out.println("Prim    : " + mst);
        System.out.println("Tổng trọng số MST = " + total);
    }

    // ------------------------------------------------------------ Kruskal
    public void kruskal() {
        List<Edge> sorted = new ArrayList<>(edges);
        sorted.sort(Comparator.comparingInt(e -> e.w));
        DisjointSet ds = new DisjointSet(n);
        List<Edge> mst = new ArrayList<>();
        int total = 0;
        for (Edge e : sorted) {
            if (ds.union(e.u, e.v)) {
                mst.add(e);
                total += e.w;
            }
        }
        System.out.println("Kruskal : " + mst);
        System.out.println("Tổng trọng số MST = " + total);
    }

    // ------------------------------------------------------------ Dijkstra
    public void dijkstra(int src) {
        int[] dist = new int[n];
        int[] prev = new int[n];
        Arrays.fill(dist, INF);
        Arrays.fill(prev, -1);
        dist[src] = 0;
        PriorityQueue<int[]> pq = new PriorityQueue<>(Comparator.comparingInt(a -> a[0]));
        pq.add(new int[]{0, src});
        while (!pq.isEmpty()) {
            int[] cur = pq.poll();
            int d = cur[0], u = cur[1];
            if (d > dist[u]) continue;
            for (int[] e : adj.get(u)) {
                int v = e[0], w = e[1];
                if (dist[u] + w < dist[v]) {
                    dist[v] = dist[u] + w;
                    prev[v] = u;
                    pq.add(new int[]{dist[v], v});
                }
            }
        }
        System.out.println("Dijkstra từ đỉnh " + src + ":");
        for (int v = 0; v < n; v++) {
            if (dist[v] == INF) {
                System.out.println("  " + src + " -> " + v + ": không có đường đi");
                continue;
            }
            LinkedList<Integer> path = new LinkedList<>();
            for (int x = v; x != -1; x = prev[x]) path.addFirst(x);
            System.out.println("  " + src + " -> " + v + ": " + dist[v] + " | đường đi: " + path);
        }
    }

    // ------------------------------------------------------------ Floyd-Warshall
    public void floydWarshall() {
        int[][] dist = new int[n][n];
        int[][] next = new int[n][n];
        for (int i = 0; i < n; i++) {
            Arrays.fill(dist[i], INF);
            Arrays.fill(next[i], -1);
            dist[i][i] = 0;
            next[i][i] = i;
        }
        for (Edge e : edges) {
            dist[e.u][e.v] = dist[e.v][e.u] = e.w;
            next[e.u][e.v] = e.v;
            next[e.v][e.u] = e.u;
        }
        for (int k = 0; k < n; k++)
            for (int i = 0; i < n; i++)
                for (int j = 0; j < n; j++)
                    if (dist[i][k] + dist[k][j] < dist[i][j]) {
                        dist[i][j] = dist[i][k] + dist[k][j];
                        next[i][j] = next[i][k];
                    }

        System.out.println("Ma trận khoảng cách ngắn nhất giữa mọi cặp đỉnh:");
        System.out.print("     ");
        for (int j = 0; j < n; j++) System.out.printf("%4d ", j);
        System.out.println();
        for (int i = 0; i < n; i++) {
            System.out.printf("%4d ", i);
            for (int j = 0; j < n; j++) {
                if (dist[i][j] == INF) System.out.printf("%4s ", "INF");
                else System.out.printf("%4d ", dist[i][j]);
            }
            System.out.println();
        }

        // In đường đi cho mọi cặp đỉnh (i < j)
        System.out.println("Đường đi ngắn nhất cho từng cặp đỉnh:");
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                if (next[i][j] == -1) continue;
                List<Integer> path = new ArrayList<>();
                int u = i;
                path.add(u);
                while (u != j) {
                    u = next[u][j];
                    path.add(u);
                }
                System.out.println("  " + i + " -> " + j + ": " + dist[i][j] + " | " + path);
            }
        }
    }
}