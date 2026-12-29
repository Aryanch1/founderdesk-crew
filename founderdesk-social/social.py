"""Weekly content plan that stays in draft until the owner approves."""
import argparse, json
PILLARS=["teach one useful thing","show the work","answer a real question","customer story with permission","behind the scenes","myth versus fact","weekly recap"]
def plan(brand, days=7):
    if not 1<=days<=7: raise ValueError("days 1..7")
    return {"brand":brand,"status":"draft_waiting_approval","posts":[
      {"day":i+1,"pillar":PILLARS[i],"draft_prompt":f"Write one {PILLARS[i]} post for {brand}. Owner approves before posting."} for i in range(days)]}
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--brand",default="Example Co"); p.add_argument("--days",type=int,default=7)
    a=p.parse_args(); print(json.dumps(plan(a.brand,a.days),indent=2))
