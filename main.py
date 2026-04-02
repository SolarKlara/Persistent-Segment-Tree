import sys
from utils import discretize
from tree import build,update,query
input=sys.stdin.readline
def main():
    total_queries=0
    valid_queries=0
    invalid_queries=0
    while True:
        try:
            line=input().strip()
            if not line:
                continue
            n,q=map(int,line.split())
        except:
            print("\n===== Query Statustics =====")
            print(f"Total queries:{total_queries}")
            print(f"Valid queries:{valid_queries}")
            print(f"Invalid queries:{invalid_queries}")
            print("==========================\n")
            print("\nEnd of input. Program exited.")
            break
        arr=[0]+list(map(int,input().split()))
        disc_arr,mapping,reverse_mapping=discretize(arr[1:])
        arr=[0]+disc_arr
        max_val=len(mapping)
        roots=[None]*(n+1)
        roots[0]=build(1,max_val)
        for i in range(1,n+1):
            roots[i]=update(roots[i-1],1,max_val,arr[i])
        for _ in range(q):
            total_queries+=1
            try:
                l,r,k=map(int,input().split())
            except:
                print("Invalid input format!")
                continue
            if l<1 or r>n or l>r:
                print("Error:Query interval out of bounds!")
                continue
            if k<1 or k>r-l+1:
                print("Error:k value is invalid!")
                continue
            idx=query(roots[l-1],roots[r],1,max_val,k)
            ans=reverse_mapping[idx]
            valid_queries+=1
            print(f"[Valid] Query [{l},{r}] k={k}=> Result:{ans}")
if __name__ == "__main__":
    main()