from collections import defaultdict
import sys
def merge_intervals(intervals):
    if not intervals:
        return []
    sorted_intervals=sorted(intervals,key=lambda x: x[0])
    merged=[list(sorted_intervals[0])]
    for s,e in sorted_intervals[1:]:
        last_s,last_e=merged[-1]
        if s<=last_e:
            merged[-1][1]=max(last_e,e)
        else:
            merged.append([s,e])
    return [(s,e) for s,e in merged]
def read_and_parse_input():
    first_line=input().strip()
    while not first_line:
        first_line=input().strip()
    n,k,l=map(int,first_line.split())
    diff=defaultdict(int)
    for _ in range(n):
        line=input().strip()
        while not line:
            line=input().strip()
        l,r=map(int,line.split())
        diff[l]+=1
        diff[r+1]-=1
    return n,k,l,diff
def analyze_overload_intervals(diff,k):
    events=sorted(diff.keys())
    if not events:
        return [],[],[]
    prev=events[0]
    current_layer=0
    fixable_raw=[]
    unfixable_raw=[]
    all_overload_raw=[]
    for curr in events[1:]:
        if prev>=curr:
            prev=curr
            continue
        current_layer+=diff[prev]
        interval=(prev,curr)
        if current_layer>k:
            all_overload_raw.append(interval)
            if current_layer==k+1:
                fixable_raw.append(interval)
            else:
                unfixable_raw.append(interval)
        prev=curr
    return fixable_raw,unfixable_raw,all_overload_raw
def find_max_fixable_length(fixable,all_overload,l):
    max_fix=0
    if not fixable or not all_overload:
        return max_fix
    for overload_s,overload_e in all_overload:
        start_candidates=[
            overload_s,
            max(overload_e-l+1,0)
        ]
        for s in start_candidates:
            end_l=s+l-1
            current_fix=0
            ptr_fix=0
            while ptr_fix<len(fixable):
                fix_s,fix_e=fixable[ptr_fix]
                if fix_e<=s:
                    ptr_fix+=1
                    continue
                if fix_s>end_l:
                    break
                overlap_s=max(fix_s,s)
                overlap_e=min(fix_e,end_l)
                current_fix+=overlap_e-overlap_s
                ptr_fix+=1
            max_fix=max(max_fix,current_fix)
    return max_fix
def calculate_min_overload(fixable,unfixable,max_fix):
    total_fixable=sum(e-s for s,e in fixable)
    total_unfixable=sum(e-s for s,e in unfixable)
    return total_unfixable+total_fixable-max_fix
def main():
    n,k,l,diff=read_and_parse_input()
    fixable_raw,unfixable_raw,all_overload_raw=analyze_overload_intervals(diff,k)
    fixable_raw=merge_intervals(fixable_raw)
    unfixable_raw=merge_intervals(unfixable_raw)
    all_overload_raw=merge_intervals(all_overload_raw)
    max_fix=find_max_fixable_length(fixable_raw,all_overload_raw,l)
    min_overload=calculate_min_overload(fixable_raw,unfixable_raw,max_fix)
    print(min_overload)
if __name__=="__main__":
    main()

