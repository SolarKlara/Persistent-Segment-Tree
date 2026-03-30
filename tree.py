class Node:
    def __init__(self,left=None,right=None,sum=0):
        self.right=right
        self.left=left
        self.sum=sum
def build(l,r):
    node=Node()
    if l==r:
        return node
    mid=(l+r)//2
    node.left=build(l,mid)
    node.right=build(mid+1,r)
    return node
def update(prev,l,r,pos):
    node=Node()
    node.left=prev.left
    node.right=prev.right
    node.sum=prev.sum+1
    if l==r:
        return node
    mid=(l+r)//2
    if pos<=mid:
        node.left=update(prev.left,l,mid,pos)
    else:
        node.right=update(prev.right,mid+1,r,pos)
    return node