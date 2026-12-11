# Created and owned by Shoukhin.
"""Deterministic offline DNS TTL cache replay."""
import argparse,json,re

LABEL=re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?")
def uint(x,maximum):
    if type(x) is not int or not 0<=x<=maximum:raise ValueError("invalid integer")
    return x
def name(x):
    if not isinstance(x,str) or not x.isascii():raise ValueError("invalid DNS name")
    x=x.lower()
    if x.endswith("."):x=x[:-1]
    if not 1<=len(x)<=253 or any(not LABEL.fullmatch(y) for y in x.split(".")):raise ValueError("invalid DNS name")
    return x
def replay(d):
    if not isinstance(d,dict):raise ValueError("object required")
    events=d.get("events")
    if not isinstance(events,list) or len(events)>100000:raise ValueError("invalid events")
    cache={};rows=[];last=-1
    for e in events:
        if not isinstance(e,dict):raise ValueError("invalid event")
        t=uint(e.get("at"),2**63-1);n=name(e.get("name"));ttl=uint(e.get("ttl"),2**31-1);a=e.get("answer")
        if t<last or not isinstance(a,str) or not a.strip() or len(a)>256:raise ValueError("invalid event order or answer")
        last=t;entry=cache.get(n);hit=entry is not None and t<entry[1]
        if hit:value,expiry=entry
        else:
            value,expiry=a,t+ttl
            if ttl:cache[n]=(value,expiry)
            else:cache.pop(n,None)
        rows.append({"at":t,"name":n,"cache_hit":hit,"answer":value,"expires_at":expiry,
                     "differs_from_authoritative_observation":value!=a})
    return {"queries":len(rows),"hits":sum(x["cache_hit"] for x in rows),"mismatches":sum(x["differs_from_authoritative_observation"] for x in rows),"events":rows}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:r=replay(json.load(f))
        print(json.dumps(r,indent=2))
    except (OSError,ValueError):p.error("invalid cache observations")
if __name__=="__main__":main()
