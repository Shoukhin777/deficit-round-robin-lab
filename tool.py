# Created and owned by Shoukhin.
"""Deterministic deficit round-robin simulation over finite queues."""
import argparse
from collections import deque
import json

def integer(v,lo,hi):
    if type(v) is not int or not lo<=v<=hi: raise ValueError("invalid integer")
    return v

def simulate(base_quantum,flows):
    q=integer(base_quantum,1,10**9)
    if not isinstance(flows,list) or len(flows)>1000:
        raise ValueError("invalid flow list")
    ids=set()
    states=[]
    total_packets=0
    for f in flows:
        if not isinstance(f,dict): raise ValueError("invalid flow")
        name=f.get("id")
        if not isinstance(name,str) or not name.strip() or name in ids:
            raise ValueError("invalid flow ID")
        ids.add(name)
        weight=integer(f.get("weight"),1,1000)
        packets=f.get("packets")
        if not isinstance(packets,list): raise ValueError("invalid packet queue")
        total_packets+=len(packets)
        if total_packets>100000: raise ValueError("packet count limit exceeded")
        sizes=[integer(v,1,10**9) for v in packets]
        states.append({"id":name,"quantum":q*weight,"queue":deque(sizes),"credit":0,"packets":0,"bytes":0})
    active=[s for s in states if s["queue"]]
    rounds=0
    trace=[]
    while active:
        rounds+=1
        sent=False
        for s in active:
            s["credit"]+=s["quantum"]
            while s["queue"] and s["queue"][0]<=s["credit"]:
                size=s["queue"].popleft()
                s["credit"]-=size
                s["packets"]+=1;s["bytes"]+=size
                trace.append({"round":rounds,"flow":s["id"],"bytes":size})
                sent=True
            if not s["queue"]: s["credit"]=0
        active=[s for s in active if s["queue"]]
        if active and not sent:
            until=min((s["queue"][0]-s["credit"]+s["quantum"]-1)//s["quantum"] for s in active)
            skip=max(0,until-1)
            if skip:
                rounds+=skip
                for s in active: s["credit"]+=skip*s["quantum"]
    return {"rounds":rounds,"packets":total_packets,"trace":trace,
            "flows":[{"id":s["id"],"sent_packets":s["packets"],"sent_bytes":s["bytes"]} for s in states]}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f: x=json.load(f)
        if not isinstance(x,dict): raise ValueError("object required")
        print(json.dumps(simulate(x.get("base_quantum"),x.get("flows")),indent=2))
    except (OSError,ValueError): p.error("invalid queue scenario")
if __name__=="__main__": main()
