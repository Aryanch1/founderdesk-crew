"""Ticket sorting against written house rules. Unclear means a person decides."""
import argparse, json
DEFAULT_POLICY={"refund_days":30,"auto_topics":["shipping status","how to use","hours"]}
def triage(ticket, policy=None):
    policy=policy or DEFAULT_POLICY; low=ticket.lower()
    if any(w in low for w in ["chargeback","lawyer","safety","injury","fraud"]):
        return {"route":"person_now","reason":"sensitive topic"}
    if "refund" in low:
        return {"route":"person","reason":f"money decision; house window is {policy['refund_days']} days, owner approves"}
    if any(t in low for t in policy["auto_topics"]):
        return {"route":"draft_reply","reason":"covered by house rules; owner approves before sending"}
    return {"route":"person","reason":"no clear house rule covers this"}
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("ticket",nargs="?",default="Where is my shipping status?")
    print(json.dumps(triage(p.parse_args().ticket),indent=2))
