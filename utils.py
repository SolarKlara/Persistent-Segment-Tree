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

def get_last_occurance(arr):#去重标记
    last_pos=dict()
    last_occur=[0]*(len(arr))
    for i in range(len(arr)-1,0,-1):
        if arr[i] not in last_pos:
            last_occur[i]=1
            last_pos[arr[i]]=i
        else:
            last_occur[i]=0
    prefix_sum=[0]*(len(arr))
    for i in range(1,len(arr)):
        prefix_sum[i]=prefix_sum[i-1]+last_occur[i]
    return last_occur,prefix_sum