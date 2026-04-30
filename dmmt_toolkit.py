# ==============================
# DMMT TOOLKIT
# ==============================

# ==============================
# TASK 1: BINARY SEARCH TREE
# ==============================

class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert
    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if not node:
            return BSTNode(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        else:
            node.right = self._insert(node.right, key)
        return node

    # Search
    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if not node:
            return False
        if node.key == key:
            return True
        elif key < node.key:
            return self._search(node.left, key)
        else:
            return self._search(node.right, key)

    # Find minimum (used in delete)
    def find_min(self, node):
        while node.left:
            node = node.left
        return node

    # Delete
    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if not node:
            return node

        if key < node.key:
            node.left = self._delete(node.left, key)

        elif key > node.key:
            node.right = self._delete(node.right, key)

        else:
            # Case 1: No child
            if not node.left and not node.right:
                return None

            # Case 2: One child
            if not node.left:
                return node.right
            elif not node.right:
                return node.left

            # Case 3: Two children
            temp = self.find_min(node.right)
            node.key = temp.key
            node.right = self._delete(node.right, temp.key)

        return node

    # Inorder Traversal
    def inorder(self):
        result = []
        self._inorder(self.root, result)
        print("Inorder:", result)

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.key)
            self._inorder(node.right, result)


# ==============================
# TASK 2: GRAPH (Adjacency List)
# ==============================

class Graph:
    def __init__(self):
        self.adj = {}

    def add_edge(self, u, v, w):
        if u not in self.adj:
            self.adj[u] = []
        self.adj[u].append((v, w))

    def print_graph(self):
        print("\nAdjacency List:")
        for node in self.adj:
            print(node, "->", self.adj[node])

    # BFS
    def bfs(self, start):
        visited = set()
        queue = [start]
        print("\nBFS Traversal:", end=" ")

        while queue:
            node = queue.pop(0)
            if node not in visited:
                print(node, end=" ")
                visited.add(node)

                for neighbor, _ in self.adj.get(node, []):
                    if neighbor not in visited:
                        queue.append(neighbor)
        print()

    # DFS
    def dfs(self, start):
        visited = set()
        print("\nDFS Traversal:", end=" ")
        self._dfs(start, visited)
        print()

    def _dfs(self, node, visited):
        if node not in visited:
            print(node, end=" ")
            visited.add(node)

            for neighbor, _ in self.adj.get(node, []):
                self._dfs(neighbor, visited)


# ==============================
# TASK 3: HASH TABLE (Separate Chaining)
# ==============================

class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]  # list of lists

    def hash_function(self, key):
        return key % self.size

    def insert(self, key):
        index = self.hash_function(key)
        if key not in self.table[index]:
            self.table[index].append(key)

    def search(self, key):
        index = self.hash_function(key)
        return key in self.table[index]

    def display(self):
        print("\nHash Table:")
        for i, chain in enumerate(self.table):
            print(f"{i}: {chain}")


# ==============================
# MAIN DEMO
# ==============================

def main():
    print("===== TASK 1: BST =====")

    bst = BST()

    # Insert
    values = [50, 30, 70, 20, 40, 60, 80]
    for v in values:
        bst.insert(v)

    print("After insertion:")
    bst.inorder()

    # Search
    print("\nSearch 20:", bst.search(20))
    print("Search 90:", bst.search(90))

    # Delete leaf
    print("\nDelete leaf node (20):")
    bst.delete(20)
    bst.inorder()

    # Create one-child case
    bst.insert(65)
    print("\nDelete node with one child (60):")
    bst.delete(60)
    bst.inorder()

    # Delete two children
    print("\nDelete node with two children (30):")
    bst.delete(30)
    bst.inorder()

    # ==========================
    print("\n===== TASK 2: GRAPH =====")

    g = Graph()

    edges = [
        ('A','B',2), ('A','C',4),
        ('B','D',7), ('B','E',3),
        ('C','E',1), ('D','F',5),
        ('E','D',2), ('E','F',6),
        ('C','F',8)
    ]

    for u,v,w in edges:
        g.add_edge(u,v,w)

    g.print_graph()
    g.bfs('A')
    g.dfs('A')

    # ==========================
    print("\n===== TASK 3: HASH TABLE =====")

    ht = HashTable()

    keys = [10, 20, 15, 7, 32, 25]
    for key in keys:
        ht.insert(key)

    ht.display()

    print("\nSearch 15:", ht.search(15))
    print("Search 99:", ht.search(99))


if __name__ == "__main__":
    main()