import sys
from utils import discretize
from utils import trace_path
from tree import build,update,query

def main():
    data=[]
    print("Please iput the data, enter the -1 to stop the input")
    for line in sys.stdin:
        line=line.strip()
        if not line:
            continue
        if line=='-1':
            break
        data.extend(line.split())
    ptr=0
    total_queries=0
    valid_queries=0
    invalid_queries=0
    #Batch3: Support multiple test cases in a loop
    while ptr<len(data):
        n=int(data[ptr])
        q=int(data[ptr+1])
        ptr+=2
        arr=[0]+list(map(int,data[ptr:ptr+n]))
        ptr+=n
        disc_arr,mapping,reverse_mapping=discretize(arr[1:])
        arr=[0]+disc_arr
        max_val=len(mapping)
        roots=[None]*(n+1)
        roots[0]=build(1,max_val)
        for i in range(1,n+1):
            roots[i]=update(roots[i-1],1,max_val,arr[i])
        #Process all queries
        for _ in range(q):
            total_queries+=1
            l=int(data[ptr])
            r=int(data[ptr+1])
            k=int(data[ptr+2])
            ptr+=3
            if l<1 or r>n or l>r:
                invalid_queries+=1
                continue
            if k<1 or k>r-l+1:
                invalid_queries+=1
                continue
            #Core query logic
            res_idx=query(roots[l-1],roots[r],1,max_val,k)
            ans=reverse_mapping[res_idx]
            valid_queries+=1
            print(f"[Valid] Query [{l},{r}] k={k} => Result:{ans}")

    #展示离散化过程
    print('\n=====Discretization=====')
    print("Original array:",arr[1:])
    print("Compressed array:",disc_arr)
    print("Mapping(value->rank):",mapping)
    print("==========================\n")
    #打印版本演化
    print("=====Version Building=====")
    for i in range(1,n+1):
        print(f"Version {i}：Insert {reverse_mapping[arr[i]]}")
    #记录路径
    path=trace_path(1,max_val,arr[i])
    print(f"Update path:{path}")
    print("\n===== Query Statistics =====")
    print(f"Total queries:{total_queries}")
    print(f"Valid queries:{valid_queries}")
    print(f"Invalid queries:{invalid_queries}")
    print("==========================\n")
if __name__ == "__main__":
    main()