"""Deterministic buyer model. Assumptions in, arithmetic out. Not a survey."""
import argparse, json, random
SEGMENTS=[("busy operators",0.9),("budget watchers",0.55),("early adopters",1.15),("skeptics",0.35)]
OBJECTIONS=["price feels high","unclear payoff","switching effort","trust is not earned yet"]
def simulate(price, pain, reach, seed=7, n=10000):
    if price<=0 or not 1<=pain<=10 or reach<0: raise ValueError("price>0, pain 1..10, reach>=0")
    rng=random.Random(seed); buyers=0; fair=[]; objections={}
    for i in range(n):
        name,mult=SEGMENTS[i%len(SEGMENTS)]
        willingness=price*mult*rng.uniform(0.5,1.6)*(pain/6)
        if willingness>=price:
            buyers+=1; fair.append(willingness)
        else:
            o=OBJECTIONS[rng.randrange(len(OBJECTIONS))]; objections[o]=objections.get(o,0)+1
    rate=buyers/n
    return {"modeled_people":n,"buy_rate":round(rate,4),"expected_buyers_from_reach":round(reach*rate),
      "median_willing_price_among_buyers":round(sorted(fair)[len(fair)//2],2) if fair else None,
      "top_objection":max(objections,key=objections.get) if objections else None,
      "assumptions":{"price":price,"pain_1_to_10":pain,"reach":reach,"seed":seed},
      "warning":"Model from stated assumptions, not real customer evidence."}
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--price",type=float,default=49); p.add_argument("--pain",type=float,default=7); p.add_argument("--reach",type=int,default=1000); p.add_argument("--seed",type=int,default=7)
    a=p.parse_args(); print(json.dumps(simulate(a.price,a.pain,a.reach,a.seed),indent=2))
