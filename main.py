import sys
from utils import discretize,trace_path
from tree import build,update,query,query_sum
sys.setrecursionlimit(100000)

def main():
    #外壳套入循环 支持循环互动
    #交互层
    while True:
        print("=====可持久化线段树交互系统=====")
        print("先输入数组大小数 空格后输入要测试的用例数量")
        print("每个查询固定在行内输入空格隔开的三个数字")
        print("若要查询区间第k小 输入三位数字l、r、k;若要查询区间去重元素个数 输入区间l、r之后输入-1补齐第三位")
        print("在结束了用例的输入后 写下-1来进行结果输出")
        print("如果输入错误 写入“restart”以便重新开始")
        print("如果想退出这个程序 请输入'exit'")
        data=[]
        valid_input=True
        for line in sys.stdin:
            line=line.strip()
            if not line:
                continue
            if line=='-1':
                break
            if line.lower()=="restart":
                valid_input=False
                break
            if line.lower()=="exit":
                print("Program out")
                return
            try:
                temp=line.split()
                for t in temp:
                    int (t)
                data.extend(temp)
            except ValueError:
                print(f"Warning:Invalid number")
                continue
        if not valid_input:
            continue
    #数据预处理层
        ptr=0
        total_queries=0
        valid_queries=0
        invalid_queries=0
        
        while ptr<len(data):
            try:
                n=int(data[ptr])
                q=int(data[ptr+1])
            except(IndexError,ValueError):
                print("Warning:Invalid test case!")
                break
            ptr+=2
            if ptr+n>len(data):
                print("Warning:Insufficient data")
                break
            arr=[0]+list(map(int,data[ptr:ptr+n]))
            ptr+=n
            disc_arr,mapping,reverse_mapping=discretize(arr[1:])#离散化
            arr=[0]+disc_arr
            max_val=len(mapping)
            #普通可持久化主席树 
            roots=[None]*(n+1)
            roots[0]=build(1,max_val)
            for i in range(1,n+1):
                roots[i]=update(roots[i-1],1,max_val,arr[i],1)
            #区间去重主席树(正序)
            unique_roots=[None]*(n+1)
            unique_roots[0]=build(1,n)
            last_pos={}
            for i in range(1,n+1):
                root=unique_roots[i-1]
                if arr[i] in last_pos:
                    root=update(root,1,n,last_pos[arr[i]],-1)
                root=update(root,1,n,i,+1)
                unique_roots[i]=root
                last_pos[arr[i]]=i
    #查询处理层
            for _ in range(q):
                total_queries+=1
                try:
                    l=int(data[ptr])
                    r=int(data[ptr+1])
                    k=int(data[ptr+2])
                except (IndexError,ValueError):
                    invalid_queries+=1
                    ptr+=3
                    print(f"Warning:Invalid query params!")
                    continue
                ptr+=3
                if l<1 or r>n or l>r:
                    invalid_queries+=1
                    continue
                if k!=-1 and (k<1 or k>r-l+1):
                    invalid_queries+=1
                    continue
                if k == -1:#查询区间去重元素
                    ans = query_sum(unique_roots[r],1,n,l,r)
                    valid_queries+=1
                    print(f"[Unique] Query [{l},{r}] => Result:{ans}")
                else:#查询第k小
                    res_idx=query(roots[l-1],roots[r],1,max_val,k)
                    ans=reverse_mapping[res_idx]
                    query_path=trace_path(1,max_val,res_idx)
                    path_info=f",Query path:{query_path}"
                    valid_queries+=1
                    print(f"[Valid] Query [{l},{r}] k={k} => Result:{ans}{path_info}")
    #交互结果展示可视化层
        print('\n=====Discretization=====')
        print("Original array:",arr[1:] if 'arr' in locals() else "N/A")
        print("Compressed array:",disc_arr if 'disc_arr' in locals() else "N/A")
        print("Mapping(value->rank):",mapping if 'mapping' in locals() else "N/A")
        print("=========================\n")
        if 'n' in locals() and 'arr' in locals() and 'reverse_mapping' in locals():
            print("=====Version Building=====")
            for i in range(1,n+1):
                val=reverse_mapping[arr[i]]
                path=trace_path(1,max_val,arr[i])
                print(f"Version {i}：Insert {val},Update path:{path}")
            print("==========================\n")
        print("=====Query Statistics=====")
        print(f"Total queries:{total_queries}")
        print(f"Valid queries:{valid_queries}")
        print(f"Invalid queries:{invalid_queries}")
        print("==========================\n")
if __name__ == "__main__":
    main()