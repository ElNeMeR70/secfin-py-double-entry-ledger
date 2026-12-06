"""secfin-py-double-entry-ledger — Zero-float integer minor-unit double-entry accounting journal verifier."""
def is_balanced(entries):
    debits = sum(amt for side, amt in entries if side == 'DR')
    credits = sum(amt for side, amt in entries if side == 'CR')
    return debits == credits and debits > 0
