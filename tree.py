class Node:#节点
    def __init__(self,left=None,right=None,sum=0):
        self.right=right
        self.left=left
        self.sum=sum

def build(l,r):#建空树
    node=Node()
    if l==r:
        return node
    mid=(l+r)//2
    node.left=build(l,mid)
    node.right=build(mid+1,r)
    return node

def update(prev,l,r,pos,delta):#插入新版本
    node=Node(prev.left,prev.right,prev.sum+delta)#撤销旧贡献 使用delta来实现状态机
    if l==r:
        return node
    mid=(l+r)//2
    if pos<=mid:
        node.left=update(prev.left,l,mid,pos,delta)
    else:
        node.right=update(prev.right,mid+1,r,pos,delta)
    return node

def query(u,v,l,r,k):#查询第k小 主功能1
    if l==r:
        return l
    mid=(l+r)//2
    cnt=v.left.sum-u.left.sum
    if k<=cnt:
        return query(u.left,v.left,l,mid,k)
    else:
        return query(u.right,v.right,mid+1,r,k-cnt)

def query_sum(node,l,r,ql,qr):#查询区间[l,r]统计个数 主功能2
    if ql<=l and r<=qr:
        return node.sum
    mid=(l+r)//2
    res=0
    if ql<=mid:
        res+=query_sum(node.left,l,mid,ql,qr)
    if qr>mid:
        res+=query_sum(node.right,mid+1,r,ql,qr)
    return res