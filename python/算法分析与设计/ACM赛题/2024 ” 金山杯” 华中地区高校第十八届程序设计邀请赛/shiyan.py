import sys
def main():
    data = sys.stdin.read().split()
    ptr = 0
    def get():
        nonlocal ptr
        x = int(data[ptr])
        ptr += 1
        return x
    # 之后所有取数字全部写 get() 即可
    n = get()
    m = get()