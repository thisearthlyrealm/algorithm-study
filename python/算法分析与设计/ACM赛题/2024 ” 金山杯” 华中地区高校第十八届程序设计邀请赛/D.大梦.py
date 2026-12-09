import sys
MOD=998244353
MAX=10**5+10
def pre_inv():
    inv=[0]*MAX
    inv[1]=1
    for i in range(2,MAX):
        inv[i]=MOD-MOD//i*inv[MOD%i]%MOD
    return inv
def pre_harmonic(inv):
    H=[0]*MAX
    for i in range(1,MAX):
        H[i]=(H[i-1]+inv[i])%MOD
    return H
def main():
    input=sys.stdin.readline
    inv=pre_inv()
    H=pre_harmonic(inv)
    n=int(input())
    ans=(n-H[n])%MOD
    print(ans)
if __name__=="__main__":
    main()