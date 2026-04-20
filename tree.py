#节点类 每次更新未修改的节点要共享
class Node:
    def __init__(self,left=None,right=None,sum=0):
        self.right=right
        self.left=left
        self.sum=sum
#构建空的可持久化线段树
def build(l,r):
    node=Node()
    if l==r:
        return node
    mid=(l+r)//2
    node.left=build(l,mid)
    node.right=build(mid+1,r)
    return node
#更新指定位置计数
def update(prev,l,r,pos):
    node=Node(prev.left,prev.right,prev.sum+1)
    if l==r:
        return node
    mid=(l+r)//2
    if pos<=mid:
        node.left=update(prev.left,l,mid,pos)
    else:
        node.right=update(prev.right,mid+1,r,pos)
    return node
#查询区间中第k小的数 利用前缀版本树差值
def query(u,v,l,r,k):
    if l==r:
        return l
    mid=(l+r)//2
    cnt=v.left.sum-u.left.sum
    if k<=cnt:
        return query(u.left,v.left,l,mid,k)
    else:
        return query(u.right,v.right,mid+1,r,k-cnt)
#查询区间[l,r]中不同元素个数 利用前缀和数组 统计区间内最后一次出现的元素个数
def query_unique_count(prefix_sum,l,r):
    return prefix_sum[r]-prefix_sum[l-1]