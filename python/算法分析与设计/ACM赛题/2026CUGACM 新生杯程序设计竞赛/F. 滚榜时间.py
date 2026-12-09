import sys
from collections import defaultdict
class Team:
    def __init__(self,name):
        self.name=name
        self.ac_cnt=0
        self.penalty=0
        self.prob_ac=dict()
        self.wrong=defaultdict(int)
        self.unrevealed=[]
        self.done=False
def parse_time(s):
    h,m,s=s.split(":")
    return int(h)*3600+int(m)*60+int(s)
def team_cmp(team):
    return (-team.ac_cnt,team.penalty,team.name)
def main():
    input=sys.stdin.readline
    n,m,k=map(int,input().split())
    teams=dict()
    for _ in range(k):
        parts=input().split()
        timestr=parts[0]
        prob=parts[1]
        name=parts[2]
        res=''.join(parts[3:])
        sec=parse_time(timestr)
        freeze=4*3600
        if name not in teams:
            teams[name]=Team(name)
        t=teams[name]
        if t.prob_ac.get(prob,False):
            continue
        if res=="Accepted":
            minute=sec//60
            add_pen=minute+t.wrong[prob]*20
            if sec<=freeze:
                t.ac_cnt+=1
                t.penalty+=add_pen
                t.prob_ac[prob]=True
            else:
                t.unrevealed.append((prob,add_pen))
        else:
            t.wrong[prob]+=1
    for team in teams.values():
        team.unrevealed.sort()
    alive=list(teams.values())
    while True:
        cur=[t for t in alive if not t.done]
        if not cur:
            break
        cur.sort(key=team_cmp)
        last=cur[-1]
        print(last.name)
        if not last.unrevealed:
            last.done=True
            continue
        p,add=last.unrevealed.pop(0)
        last.ac_cnt+=1
        last.penalty+=add
        last.prob_ac[p]=True
if __name__=="__main__":
    main()


