"""Generic resource-arrival timing example. No product specifications or measured results."""
def ledger(capacity, starting_balance, events):
    """Events are ('input' or 'demand', nonnegative integer units)."""
    if not 0 <= starting_balance <= capacity:
        raise ValueError("invalid starting balance")
    balance, served, missed, spilled = starting_balance, 0, 0, 0
    received = 0
    for kind, amount in events:
        if not isinstance(amount, int) or amount < 0:
            raise ValueError("invalid amount")
        if kind == "input":
            received += amount
            balance += amount
            spill = max(0, balance-capacity)
            balance -= spill
            spilled += spill
        elif kind == "demand":
            delivered = min(balance, amount)
            balance -= delivered
            served += delivered
            missed += amount-delivered
        else:
            raise ValueError("invalid event type")
    assert starting_balance + received == served + balance + spilled
    return {"served": served, "missed": missed, "ending_balance": balance, "spilled": spilled}

if __name__ == "__main__":
    early = ledger(10, 0, [("input", 4), ("demand", 4)])
    late = ledger(10, 0, [("demand", 4), ("input", 4)])
    assert early["served"] == 4 and early["missed"] == 0
    assert late["served"] == 0 and late["ending_balance"] == 4
    print("Same aggregate input and demand; different service timing.", early, late)
