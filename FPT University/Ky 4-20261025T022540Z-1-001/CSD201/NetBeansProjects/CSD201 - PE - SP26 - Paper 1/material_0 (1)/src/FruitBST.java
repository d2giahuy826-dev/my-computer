
import java.io.RandomAccessFile;

public class FruitBST {

    class Node {

        Fruit info;
        Node left, right;

        Node(Fruit x) {
            info = x;
            left = right = null;
        }
    }

    Node root;

    public FruitBST() {
        root = null;
    }

    public void ftraverse(RandomAccessFile f, Node root) throws Exception {
        if (root == null) {
            return;
        }
        this.ftraverse(f, root.left);
        f.writeBytes("(" + root.info.fruitId + "," + root.info.name + "," + root.info.quantity + "," + root.info.price + ")");
        this.ftraverse(f, root.right);
    }

    public void ftraverse(RandomAccessFile f) throws Exception {
        if (root == null) {
            f.writeBytes("Empty\r\n");
            return;
        }
        this.ftraverse(f, root);
    }

    public void insert(Fruit fruit) {
        // ---------- Student's code starts from here ----------
        // Students are welcomed to use any helper function(s)

        this.root = this.add(this.root, fruit);

        // -----------------------------------------------------
    }

    public Node add(Node root, Fruit fruit) {
        if (root == null) {
            return new Node(fruit);
        }
        int cmp = fruit.fruitId.compareTo(root.info.fruitId);
        if (cmp < 0) {
            root.left = this.add(root.left, fruit);
        } else if (cmp > 0) {
            root.right = this.add(root.right, fruit);
        }
        return root;
        // cmp == 0: id đã tồn tại -> bỏ qua, không làm gì
    }

    public int countInRange(String minId, String maxId) {
        int count = 0;
        // ---------- Student's code starts from here ----------
        // Students are welcomed to use any helper function(s)
        count = this.countHelper(this.root, minId, maxId);
        // -----------------------------------------------------

        return count;
    }

    public int countHelper(Node root, String minId, String maxId) {
        if (root == null) {
            return 0;
        }
        String id = root.info.fruitId;
        int result = 0;

        // node hiện tại nằm trong khoảng [minId, maxId] thì tính 1
        if (id.compareTo(minId) >= 0 && id.compareTo(maxId) <= 0) {
            result = 1;
        }
        // id lớn hơn minId thì bên trái còn có thể có node hợp lệ
        if (id.compareTo(minId) > 0) {
            result += this.countHelper(root.left, minId, maxId);
        }
        // id nhỏ hơn maxId thì bên phải còn có thể có node hợp lệ
        if (id.compareTo(maxId) < 0) {
            result += this.countHelper(root.right, minId, maxId);
        }
        return result;
    }
}
