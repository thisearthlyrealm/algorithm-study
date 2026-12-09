import sys
def calculate_area(t,xs,ys):
    x_max=x_min=xs[0][0]*t+xs[0][1]
    for a,b in xs[1:]:
        x=a*t+b
        if x>x_max:
            x_max=x
        elif x<x_min:
            x_min=x
    w=x_max-x_min
    y_max=y_min=ys[0][0]*t+ys[0][1]
    for c,d in ys[1:]:
        y=c*t+d
        if y>y_max:
            y_max=y
        elif y<y_min:
            y_min=y
    h=y_max-y_min
    return w*h
def ternary_area(xs,ys):
    left=0.0
    right=1e14
    for _ in range(100):
        if right-left<1e-12:
            break
        m1=left+(right-left)/3
        m2=right-(right-left)/3
        s1=calculate_area(m1,xs,ys)
        s2=calculate_area(m2,xs,ys)
        if s1<s2:
            right=m2
        else:
            left=m1
    return calculate_area((left+right)/2,xs,ys)
def main():
    n=int(input())
    xs=[]
    ys=[]
    for _ in range(n):
        line=input().strip()
        parts=line.split()
        x=int(parts[0])
        y=int(parts[1])
        di=parts[2]
        if di in ['U','D']:
            a=0
            b=x
        elif di=='L':
            a=-1
            b=x
        else:
            a=1
            b=x
        xs.append((a,b))
        if di in ['L','R']:
            c=0
            d=y
        elif di=='U':
            c=1
            d=y
        else:
            c=-1
            d=y
        ys.append((c,d))
    min_area=ternary_area(xs,ys)
    formatted="{0:.10f}".format(min_area)
    if '.' in formatted:
        formatted=formatted.rstrip('0').rstrip('.')
    print(formatted)
if __name__=="__main__":
    main()