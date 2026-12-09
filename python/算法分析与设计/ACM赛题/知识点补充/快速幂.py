import sys
MOD=10**9+7
def fast_pow(a: int, b: int) -> int:
    if a==0 and b==0:
        return 1
    res=1
    a=a%MOD
    while b > 0:
        if b&1:
            res=(res*a)%MOD
        a=(a*a)%MOD
        b>>=1
    return res
def main():
    input=sys.stdin.read
    data=input().split()
    T=int(data[0])
    idx=1
    output=[]
    for _ in range(T):
        a=int(data[idx])
        b=int(data[idx+1])
        idx+=2
        output.append(str(fast_pow(a,b)))
    print('\n'.join(output))
if __name__ == "__main__":
    main()