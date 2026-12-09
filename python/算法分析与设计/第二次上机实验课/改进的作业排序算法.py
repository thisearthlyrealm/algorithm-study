class UnionFind:
    def __init__(self,size):
        self.parents=list(range(size))
    def find(self,x):
        if self.parents[x]!=x:
            self.parents[x]=self.find(self.parents[x])
        return self.parents[x]
    def union(self,x,y):
        fx=self.find(x)
        fy=self.find(y)
        if fx==fy:
            return False
        self.parents[fx]=fy
        return True
def sort_deadline(jobs):
    jobs.sort(key=lambda x:-x[2])
    max_dead=max(job[1] for job in jobs)
    uf=UnionFind(max_dead+1)
    select_job=[]
    total_profit=0
    for job_id,dead,profit in jobs:
        time=uf.find(dead)
        if time>0:
            select_job.append((job_id,dead,profit))
            total_profit+=profit
            uf.parents[time]=uf.find(time-1)
    return select_job,total_profit
