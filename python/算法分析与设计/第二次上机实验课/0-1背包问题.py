def dp_01(weight,value,bag_capacity):
    dp=[0]*(bag_capacity+1)
    n=len(weight)
    for i in range(n):
        for j in range(bag_capacity,weight[i]-1,-1):
            dp[j]=max(dp[j],dp[j-weight[i]]+value[i])
    return dp[bag_capacity]
def greedy_01(weight,value,bag_capacity):
    items=[]
    for i in range(len(weight)):
        wt=weight[i]
        val=value[i]
        ratio=val/wt
        items.append((i,wt,val,ratio))
    items.sort(key=lambda x:-x[3])
    total_val=0
    total_wt=0
    selected=[]
    for i,wt,val,ratio in items:
        if total_wt+wt<=bag_capacity:
            total_val+=val
            total_wt+=wt
            selected.append(i)
    return total_val
def main():
    w=[1,3,4,5]
    v=[1,4,5,7]
    ans1=dp_01(w,v,8)
    ans2=greedy_01(w,v,8)
    print(ans1)
    print(ans2)
if __name__=="__main__":
    main()
#对于0—1背包，贪心算法很可能无法获得最优解，还是需要01dp。