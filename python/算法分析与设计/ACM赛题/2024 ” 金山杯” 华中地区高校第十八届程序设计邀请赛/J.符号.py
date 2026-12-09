import sys
def compute_min_sum(sub_sym):
    n=len(sub_sym)+1
    a=[0]*n
    for i in range(n-1):
        if sub_sym[i]=="<":
            a[i+1]=a[i]+1
        else:
            a[i+1]=0
    for i in range(n-2,-1,-1):
        if sub_sym[i]==">":
            if a[i]<=a[i+1]:
                a[i]=a[i+1]+1
    return sum(a)
def main():
    line=input().strip()
    n,m=map(int,line.split())
    s=input().strip()
    results=[]
    for _ in range(m):
        a,b=map(int,input().split())
        sub_sym=list(s[a-1:b])
        results.append(str(compute_min_sum(sub_sym)))
    print('\n'.join(results))
if __name__=="__main__":
    main()

