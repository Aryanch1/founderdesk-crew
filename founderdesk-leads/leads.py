"""Lead ledger with approval gate, follow up cap, and stop on no."""
import argparse, json
MAX_FOLLOWUPS=3
class Ledger:
    def __init__(self): self.people={}
    def add(self,name,fit):
        if not 0<=fit<=10: raise ValueError("fit 0..10")
        self.people[name]={"fit":fit,"sent":0,"status":"new"}; return self.people[name]
    def log_send(self,name,approved):
        if not approved: raise PermissionError("owner approval required before logging a send")
        person=self.people[name]
        if person["status"]=="declined": raise PermissionError("stop on no: never message again")
        if person["sent"]>MAX_FOLLOWUPS: raise PermissionError("follow up limit reached")
        person["sent"]+=1; person["status"]="contacted"; return person
    def decline(self,name): self.people[name]["status"]="declined"; return self.people[name]
if __name__=="__main__":
    led=Ledger(); led.add("Invented Prospect",8); print(json.dumps(led.log_send("Invented Prospect",True),indent=2))
