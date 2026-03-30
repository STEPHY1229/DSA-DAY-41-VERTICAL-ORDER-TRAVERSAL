#                     VERTICAL ORDER TRAVERSAL OF A TREE


from collections import deque,defaultdict
class node:
    def __init__(self,val):
        self.val=val
        self.left=None
        self.right=None

def vertical_order(root):
    if not root:
        return 
    queue=deque([(root,0)])
    hd_map=defaultdict(list)
    while queue:
        node,hd=queue.popleft()
        hd_map[hd].append(node.val)
        if node.left:
            queue.append((node.left,hd-1))
        if node.right:
            queue.append((node.right,hd+1))
    for hd in sorted(hd_map.keys()):
        print(f"HD {hd}:{hd_map[hd]}")


root=node(1)
root.left=node(2)
root.right=node(3)
root.left.left=node(4)
root.left.right=node(5)
root.right.right=node(6)
vertical_order(root)