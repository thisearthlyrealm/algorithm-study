temperatures=[73,74,75,71,69,72,76,73]
def Monotonic_Stack(lst):
    n=len(lst)
    st=[]
    ans=[0]*n
    for i in range(n-1,-1,-1):
        t=lst[i]
        while st and t>=lst[st[-1]]:
            st.pop()
        if st:
            ans[i]=st[-1]-i
        st.append(i)
    return ans
print(Monotonic_Stack(temperatures))