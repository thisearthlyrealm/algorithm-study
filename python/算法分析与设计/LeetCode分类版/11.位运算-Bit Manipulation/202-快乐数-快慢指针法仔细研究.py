n=int(input())
a=str(n)
def happy_num(a):
    curr=set()
    while int(a)>0:
        temp=0
        for i in a:
            temp+=int(i)**2
        if temp in curr:
            return False
        if temp==1:
            return True
        curr.add(temp)
        a=str(temp)
print(happy_num(a))
def get_sum(x):
    s = 0
    while x:
        s += (x % 10) ** 2
        x = x // 10
    return s
def isHappy(n: int) -> bool:
    slow = n
    fast = get_sum(n)
    while fast != 1 and slow != fast:
        slow = get_sum(slow)
        fast = get_sum(get_sum(fast))
    return fast == 1
def main():
    n = int(input())
    print(isHappy(n))
if __name__ == "__main__":
    main()
