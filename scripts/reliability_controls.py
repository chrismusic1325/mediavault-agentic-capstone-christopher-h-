"""Pure control policy; callers supply the permitted transport.
This module never authorizes or performs network/model calls.
A time limit is passed to the transport; the caller must enforce it.
Unknown spend or a denied policy stops the run, rather than guessing cost.
"""
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation

class StopRun(RuntimeError):
    pass

@dataclass(frozen=True)
class AttemptReceipt:
    status: str
    cost_usd: str | None

def money(value):
    try:
        x=Decimal(str(value))
    except (InvalidOperation, ValueError):
        raise StopRun("Invalid cost")
    if not x.is_finite() or x < 0: raise StopRun("Invalid cost")
    return x

class Budget:
    def __init__(self, total_usd):
        self.total=money(total_usd)
        if self.total <= 0: raise StopRun("Positive workflow cap required")
        self.spent=Decimal("0")
        self.audit=[]
    def run(self, operation, *, per_call_usd, timeout_s, max_attempts=2):
        limit=money(per_call_usd)
        if limit <= 0 or type(timeout_s) not in (int,float) or not 0 < timeout_s <= 300 or type(max_attempts) is not int or not 1<=max_attempts<=2:
            raise StopRun("Invalid bounded operation settings")
        for i in range(1,max_attempts+1):
            available=self.total-self.spent
            cap=min(limit,available)
            if cap<=0: raise StopRun("Workflow budget exhausted")
            try:
                receipt=operation(timeout_s=timeout_s,cap_usd=cap)
            except Exception as e:
                self.audit.append({"attempt":i,"status":"unknown_cost_failure"})
                raise StopRun("Operation failed with unknown cost; no retry") from e
            if not isinstance(receipt,AttemptReceipt) or receipt.cost_usd is None:
                self.audit.append({"attempt":i,"status":"missing_cost"})
                raise StopRun("Unverifiable spend; no retry")
            cost=money(receipt.cost_usd)
            self.spent+=cost
            self.audit.append({"attempt":i,"status":receipt.status,"cost_usd":str(cost),"requested_cap_usd":str(cap),"timeout_s":timeout_s})
            if cost>cap or self.spent>self.total: raise StopRun("Observed budget exceeded")
            if receipt.status=="success": return receipt
            if receipt.status!="transient": raise StopRun("Operation rejected, denied, or failed")
        raise StopRun("Bounded retry exhausted")
