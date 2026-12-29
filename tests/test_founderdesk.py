import importlib.util, pathlib, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
def load(folder,file):
    spec=importlib.util.spec_from_file_location(file,ROOT/folder/file); mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
class FounderDeskTests(unittest.TestCase):
    def test_customers_deterministic(self):
        m=load("founderdesk-customers","customers.py")
        a=m.simulate(49,7,1000); b=m.simulate(49,7,1000)
        self.assertEqual(a,b); self.assertGreater(a["buy_rate"],0); self.assertIn("not real",a["warning"])
    def test_rival_gaps(self):
        m=load("founderdesk-rival","rival.py"); r=m.teardown("Free trial. Get started.")
        self.assertTrue(r["signals_present"]["free_offer"]); self.assertIn("guarantee",r["gaps_to_test"])
    def test_social_draft_only(self):
        m=load("founderdesk-social","social.py"); r=m.plan("Invented Co",3)
        self.assertEqual(r["status"],"draft_waiting_approval"); self.assertEqual(len(r["posts"]),3)
    def test_leads_approval_and_stop_on_no(self):
        m=load("founderdesk-leads","leads.py"); led=m.Ledger(); led.add("Invented Prospect",9)
        with self.assertRaises(PermissionError): led.log_send("Invented Prospect",False)
        led.log_send("Invented Prospect",True); led.decline("Invented Prospect")
        with self.assertRaises(PermissionError): led.log_send("Invented Prospect",True)
    def test_support_escalates_money_and_sensitive(self):
        m=load("founderdesk-support","support.py")
        self.assertEqual(m.triage("I want a refund")["route"],"person")
        self.assertEqual(m.triage("This is fraud")["route"],"person_now")
        self.assertEqual(m.triage("shipping status please")["route"],"draft_reply")
    def test_every_skill_has_help_entry(self):
        help_text=(ROOT/"founderdesk-help"/"SKILL.md").read_text()
        for folder in ROOT.glob("founderdesk-*"):
            self.assertIn(folder.name,help_text)
if __name__=="__main__": unittest.main()
