import sys
sys.setrecursionlimit(1<<25)
MAX_VAL=10**6
class WeightSegTree:
    def __init__(self):
        self.size=1
        while self.size<MAX_VAL:
            self.size<<=1
        self.cnt=[0]*(self.size*2)
        self.sum=[0]*(self.size*2)
    def add(self,v):
        pos=v+self.size
        self.cnt[pos]+=1
        self.sum[pos]+=v
        while pos>1:
            pos>>=1
            l=pos<<1
            r=l+1
            self.cnt[pos]=self.cnt[l]+self.cnt[r]
            self.sum[pos]=self.sum[l]+self.sum[r]
    def remove(self,v):
        pos=v+self.size
        self.cnt[pos]-=1
        self.sum[pos]-=v
        while pos>1:
            pos>>=1
            l=pos<<1
            r=l+1
            self.cnt[pos]=self.cnt[l]+self.cnt[r]
            self.sum[pos]=self.sum[l]+self.sum[r]
    def get_kth_big(self,k):
        if self.cnt[k]<k:
            return 0
        pos=1
        while pos<self.size:
            l=pos<<1
            r=l+1
            if self.cnt[r]>=k:
                pos=r
            else:
                k-=self.cnt[r]
                pos=1
        return pos-self.size
    def get_count_ge(self,v):
        res=0
        l=v+self.size
        r=self.size*2-1
        while l<=r:
            if l&1:
                res+=self.cnt[l]
                l+=1
            if not r&1:
                res+=self.cnt[r]
                r-=1
            l>>=1
            r>>=1
        return res
    def get_sum_ge(self,v):
        res=0
        l=v+self.size
        r=self.size*2-1
        while l<=r:
            if l&1:
                res+=self.sum[l]
            if not r&1:
                res+=self.sum[r]
            l>>=1
            r>>=1
        return res
    def get_sum_kth(self,k):
        if k==0 or self.cnt[1]<k:
            return 0
        res=0
        pos=1
        while pos<self.size:
            l=pos<<1
            r=l+1
            if self.cnt[r]>=k:
                pos=r
            else:
                res+=self.sum[r]
                k-=self.cnt[r]
                pos=1
        res+=k*(pos-self.size)
        return res
def main():
    n,q=map(int,input().split())
    a_list=list(map(int,input().split()))
    a=[0]*(n+5)
    for i in range(1,n+1):
        a[i]=a_list[i-1]
    b_list=list(map(int,input().split()))
    b=[0]*(n+5)
    for i in range(1,n+1):
        b[i]=b_list[i-1]
    st_pre=WeightSegTree()
    A=[0]*(n+5)
    base_ans=0
    for i in range(1,n+1):
        st_pre.add(a[i])
        ki=b[i]
        ci=st_pre.get_sum_kth(ki)
        base_ans+=ci
        A[i]=st_pre.get_kth_big(ki)
    st_A=WeightSegTree()
    for i in range(1,n+1):
        st_A.add(A[i])
    pre_st=[None]*(n+5)
    st_temp=WeightSegTree()
    for i in range(1,n+1):
        st_temp.add(a[i])
        new_st=WeightSegTree()
        new_st.size=st_temp.size
        new_st.cnt=st_temp.cnt.copy()
        new_st.sum=st_temp.sum.copy()
        pre_st[i]=new_st
    ans = [0] * q
    for idx in range(q):
        x, w, y, k = map(int, input().split())
        old_a = a[x]
        old_b = b[y]
        cnt_old = st_A.get_count_ge(old_a)
        cnt_new = st_A.get_count_ge(w)
        delta1 = w * cnt_new - old_a * cnt_old
        old_cy = pre_st[y].get_sum_kth(old_b)
        new_cy = pre_st[y].get_sum_kth(k)
        delta2 = new_cy - old_cy
        total = base_ans + delta1 + delta2
        ans[idx] = total
    for num in ans:
        print(num)
if __name__ == "__main__":
    main()