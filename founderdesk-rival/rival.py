"""Teardown helper for public competitor copy the owner pastes in."""
import argparse, json, re
SIGNALS={"price_anchor":r"\$\d+","guarantee":r"guarantee|money.back","urgency":r"limited|ends soon|only \d+ left","proof":r"customers|reviews|trusted by","free_offer":r"free|trial|demo","call_to_action":r"buy now|get started|book|sign up"}
def teardown(text):
    low=text.lower(); found={k:bool(re.search(v,low)) for k,v in SIGNALS.items()}
    gaps=[k for k,v in found.items() if not v]
    return {"signals_present":found,"gaps_to_test":gaps,"word_count":len(text.split()),
      "next_step":"Verify every claim on the public page before using a gap in your own copy."}
if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("text",nargs="?",default="Free trial. Trusted by 500 customers. Get started today for $29.")
    print(json.dumps(teardown(p.parse_args().text),indent=2))
