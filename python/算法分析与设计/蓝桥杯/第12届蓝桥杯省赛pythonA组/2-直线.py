point=[[x,y] for x in range(20) for y in range(21)]
n=len(point)
ans=set()
for i in range(n):
    x1,y1=point[i][0],point[i][1]
    for j in range(i,n):
        x2,y2=point[j][0],point[j][1]
        if x1!=x2:
            k=(y2-y1)/(x2-x1)
            b=(x2*y1-x1*y2)/(x2-x1)
            if (k,b) not in ans:
                ans.add((k,b))
print(len(ans)+20)
print(40257)