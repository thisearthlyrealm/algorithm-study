import sys
MAX=2*10**5+10
def sieve():
    sieve=[True]*MAX
    sieve[0]=sieve[1]=False
    for i in range(2,MAX):
        if sieve[i]:
            for j in range(i**2,MAX,i):
                sieve[j]=False
    return sieve
def prefix(sieve):
    pre=[0]*MAX
    for i in range(1,MAX):
        pre[i]=pre[i-1]+sieve[i]
    return pre
def has_prime(l,r,pre):
    return pre[r]-pre[l-1]>0
def main():
    input=sys.stdin.readline
    l1,r1,l2,r2=map(int,input().split())
    pre=prefix(sieve())
    for i in range(l1,r1+1):
        if not has_prime(l2+i,r2+i,pre):
            print("Burnside")
            exit()
    print("Edisnrub")
if __name__=="__main__":
    main()