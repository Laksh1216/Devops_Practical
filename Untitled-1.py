def insert(root, value):
    if not root:
        return Node(value)
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if not node.left:
            node.left = Node(value)
            return
        else:
            queue.append(node.left)
        if not node.right:
            node.right = Node(value)
            return
        else:
            queue.append(node.right)