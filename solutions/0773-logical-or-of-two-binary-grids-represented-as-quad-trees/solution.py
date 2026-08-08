class Solution:
    def intersect(self, quadTree1, quadTree2):
        if quadTree1.isLeaf:
            return quadTree1 if quadTree1.val else quadTree2
        if quadTree2.isLeaf:
            return quadTree2 if quadTree2.val else quadTree1

        node = Node(False, False)
        node.topLeft = self.intersect(quadTree1.topLeft, quadTree2.topLeft)
        node.topRight = self.intersect(quadTree1.topRight, quadTree2.topRight)
        node.bottomLeft = self.intersect(quadTree1.bottomLeft, quadTree2.bottomLeft)
        node.bottomRight = self.intersect(quadTree1.bottomRight, quadTree2.bottomRight)

        children = [node.topLeft, node.topRight,
                    node.bottomLeft, node.bottomRight]

        if all(x.isLeaf and not x.val for x in children):
            return Node(False, True)
        if all(x.isLeaf and x.val for x in children):
            return Node(True, True)

        return node
