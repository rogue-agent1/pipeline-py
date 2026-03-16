#!/usr/bin/env python3
"""Data processing pipeline with composable stages."""
import argparse,json,sys
class Pipeline:
    def __init__(s): s.stages=[]
    def add(s,name,fn): s.stages.append((name,fn));return s
    def run(s,data):
        for name,fn in s.stages:
            data=fn(data);print(f"  [{name}] → {len(data) if hasattr(data,'__len__') else '?'} items")
        return data
def main():
    p=argparse.ArgumentParser();p.add_argument("file");p.add_argument("--stages",required=True,help="Comma-separated: upper,strip,dedup,sort,reverse,head:N")
    a=p.parse_args();lines=open(a.file).read().splitlines()
    pipe=Pipeline()
    for stage in a.stages.split(","):
        if ":" in stage: name,arg=stage.split(":");arg=int(arg)
        else: name=stage;arg=None
        fns={"upper":lambda d:list(map(str.upper,d)),"lower":lambda d:list(map(str.lower,d)),
             "strip":lambda d:[l.strip() for l in d],"dedup":lambda d:list(dict.fromkeys(d)),
             "sort":lambda d:sorted(d),"reverse":lambda d:list(reversed(d)),
             "nonempty":lambda d:[l for l in d if l.strip()]}
        if name=="head": pipe.add(name,lambda d,n=arg:d[:n])
        elif name=="tail": pipe.add(name,lambda d,n=arg:d[-n:])
        elif name in fns: pipe.add(name,fns[name])
    result=pipe.run(lines);print("\n".join(result))
if __name__=="__main__": main()
