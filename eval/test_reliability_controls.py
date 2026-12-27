"""Offline fake-transport unit tests; no provider call."""
import sys, unittest
from decimal import Decimal
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from scripts.reliability_controls import AttemptReceipt,Budget,StopRun

class TestControls(unittest.TestCase):
    def setUp(self): self.b=Budget("0.10"); self.calls=[]
    def op(self,*receipts):
        it=iter(receipts)
        def f(**kw):
            self.calls.append(kw); return next(it)
        return f
    def run_(self,*receipts,**kw):
        return self.b.run(self.op(*receipts),per_call_usd="0.07",timeout_s=30,**kw)
    def test_success(self):
        self.run_(AttemptReceipt("success","0.02")); self.assertEqual(len(self.calls),1)
    def test_transient_retries(self):
        self.run_(AttemptReceipt("transient","0.04"),AttemptReceipt("success","0.05"));self.assertEqual(len(self.calls),2);self.assertEqual(self.calls[1]["cap_usd"],Decimal("0.06"))
    def test_timeout_passed(self):
        self.run_(AttemptReceipt("success","0.02"));self.assertEqual(self.calls[0]["timeout_s"],30)
    def test_denial_never_retry(self):
        with self.assertRaises(StopRun): self.run_(AttemptReceipt("denied","0"))
        self.assertEqual(len(self.calls),1)
    def test_unknown_cost_never_retry(self):
        with self.assertRaises(StopRun): self.run_(AttemptReceipt("transient",None))
        self.assertEqual(len(self.calls),1)
    def test_cap_exceeded(self):
        with self.assertRaises(StopRun): self.run_(AttemptReceipt("success","0.08"))
        self.assertEqual(len(self.calls),1)
    def test_exhaustion(self):
        self.run_(AttemptReceipt("success","0.07"))
        self.run_(AttemptReceipt("success","0.03"))
        with self.assertRaises(StopRun): self.run_(AttemptReceipt("success","0"))
        self.assertEqual(len(self.calls),2)
    def test_retry_exhaustion(self):
        with self.assertRaises(StopRun): self.run_(AttemptReceipt("transient","0.01"),AttemptReceipt("transient","0.01"))
        self.assertEqual(len(self.calls),2)
    def test_exception_never_retry(self):
        def bad(**kw): raise TimeoutError("unknown charge")
        with self.assertRaises(StopRun): self.b.run(bad,per_call_usd="0.05",timeout_s=30)
        self.assertEqual(self.b.audit[-1]["status"],"unknown_cost_failure")
    def test_budget_invalid(self):
        for value in ["0","-1","NaN","Inf"]:
            with self.assertRaises(StopRun): Budget(value)
    def test_timeout_invalid(self):
        with self.assertRaises(StopRun): self.b.run(self.op(),per_call_usd="0.05",timeout_s=0)
    def test_excess_retries_invalid(self):
        with self.assertRaises(StopRun): self.run_(max_attempts=3)

if __name__=="__main__":unittest.main()
