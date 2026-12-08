import unittest,json,subprocess,sys
from datetime import date
from originfolio import review
class Tests(unittest.TestCase):
    def setUp(self):
        with open("records.json") as f: self.r=json.load(f)
        with open("claims.json") as f: self.c=json.load(f)
        self.d=date(2026,12,8)
    def test_ready(self): self.assertEqual(review(self.r,self.c,self.d)[0]["status"],"ready_for_human_review")
    def test_scope(self): self.assertIn("scope_mismatch:e1",review(self.r,self.c,self.d)[1]["flags"])
    def test_expired(self): self.assertIn("expired:e2",review(self.r,self.c,self.d)[2]["flags"])
    def test_missing(self):
        self.c[0]["evidence"]=["unknown"]
        self.assertIn("missing_record:unknown",review(self.r,self.c,self.d)[0]["flags"])
    def test_product(self):
        self.c[0]["product"]="other"; self.assertIn("wrong_product:e1",review(self.r,self.c,self.d)[0]["flags"])
    def test_pending(self):
        self.r[0]["status"]="pending"; self.assertIn("not_reviewed:e1",review(self.r,self.c,self.d)[0]["flags"])
    def test_duplicate(self):
        with self.assertRaises(ValueError): review(self.r+self.r,self.c,self.d)
    def test_empty(self):
        self.c[0]["evidence"]=[]; self.assertEqual(review(self.r,self.c,self.d)[0]["status"],"needs_evidence")
    def test_cli(self):
        data=json.loads(subprocess.check_output([sys.executable,"originfolio.py","records.json","claims.json","--as-of","2026-12-08"]))
        self.assertEqual([r["status"] for r in data],["ready_for_human_review","needs_evidence","needs_evidence"])
if __name__=="__main__": unittest.main()
