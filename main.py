import sys
from utils import discretize,trace_path,get_last_occurance
from tree import build,update,query,query_sum

def main():
    #在这里外壳套入循环 方便交互
    while True:

        data=[]
        print("=====可持久化线段树交互系统=====")
        print("先输入数组大小数 空格后输入要测试的用例数量")
        print("在结束了用例的输入后 写下-1来进行结果输出")
        print("如果输入错误 写入“restart”以便重新开始")
        print("如果想退出这个程序 请输入'exit'")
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
                temp=list(map(str,line.split()))
                for t in temp:
                    int (t)
                data.extend(temp)
            except ValueError:
                print(f"Warning:Invalid number")
                continue
        if not valid_input:
            continue
        ptr=0
        total_queries=0
        valid_queries=0
        invalid_queries=0
        #Batch3: Support multiple test cases in a loop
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
            #输入 离散 映射 建树 更新
            arr=[0]+list(map(int,data[ptr:ptr+n]))
            ptr+=n
            disc_arr,mapping,reverse_mapping=discretize(arr[1:])
            arr=[0]+disc_arr
            max_val=len(mapping)
            roots=[None]*(n+1)
            roots[0]=build(1,max_val)
            for i in range(1,n+1):
                roots[i]=update(roots[i-1],1,max_val,arr[i],1)
            # ===== 新增：区间去重主席树 =====
            unique_roots=[None]*(n+1)
            unique_roots[0]=build(1,n)  # 注意：这里是位置范围！

            last_pos={}

            for i in range(1,n+1):
                root=unique_roots[i-1]

                if arr[i] in last_pos:
                    # 删除旧位置的贡献
                    root=update(root,1,n,last_pos[arr[i]],-1)
                # 当前作为新代表
                root=update(root,1,n,i,+1)

                unique_roots[i]=root
                last_pos[arr[i]]=i
                 #对全部查询进行回应
            for _ in range(q):
                total_queries+=1
                try:
                    l=int(data[ptr])
                    r=int(data[ptr+1])
                    k=int(data[ptr+2])
                except (IndexError,ValueError):
                    invalid_queries+=1
                    ptr=min(ptr+3,len(data))
                    print(f"Warning:Invalid query params!")
                    continue
                ptr+=3
                if l<1 or r>n or l>r:
                    invalid_queries+=1
                    continue
                if k!=-1 and (k<1 or k>r-l+1):
                    invalid_queries+=1
                    continue
                #核心查询逻辑
                if k == -1:
                    ans = query_sum(unique_roots[r],1,n,l,r)
                    valid_queries+=1
                    print(f"[Unique] Query [{l},{r}] => Result:{ans}")
                else:
                    res_idx=query(roots[l-1],roots[r],1,max_val,k)
                    ans=reverse_mapping[res_idx]
                    query_path=trace_path(1,max_val,res_idx)
                    path_info=f",Query path:{query_path}"
                    valid_queries+=1
                    print(f"[Valid] Query [{l},{r}] k={k} => Result:{ans}{path_info}")
        #展示离散化过程
        print('\n=====Discretization=====')
        print("Original array:",arr[1:] if 'arr' in locals() else "N/A")
        print("Compressed array:",disc_arr if 'disc_arr' in locals() else "N/A")
        print("Mapping(value->rank):",mapping if 'mapping' in locals() else "N/A")
        print("==========================\n")
        #打印版本演化
        if 'n' in locals() and 'arr' in locals() and 'reverse_mapping' in locals():
            print("=====Version Building=====")
            for i in range(1,n+1):
                val=reverse_mapping[arr[i]]
                path=trace_path(1,max_val,arr[i])
                print(f"Version {i}：Insert {val},Update path:{path}")
        print("\n===== Query Statistics =====")
        print(f"Total queries:{total_queries}")
        print(f"Valid queries:{valid_queries}")
        print(f"Invalid queries:{invalid_queries}")
        print("==========================\n")
if __name__ == "__main__":
    main()