def discretize(arr):#离散化
    sorted_arr=sorted(set(arr))#O(n log n)
    mapping={v:i+1 for i,v in enumerate(sorted_arr)}
    reverse_mapping={i+1:v for i,v in enumerate(sorted_arr)}
    new_arr=[mapping[x] for x in arr]
    return new_arr,mapping,reverse_mapping

def trace_path(l,r,pos):#查找更新路径
    path=[]
    while l!=r:
        path.append((l,r))
        mid=(l+r)//2
        if pos<=mid:
            r=mid
        else:
            l=mid+1
    path.append((l,r))
    return path