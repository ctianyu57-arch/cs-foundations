def average_expense(amounts):
    total = 0
    for i in range(len(amounts)):
        total += amounts[i]
    return total / len(amounts)
def add_expense(record, item, amount, history=None):
    if history is None:
        history = []
    history.append((item, amount))
    record["total"] += amount
    return history
def monthly_summary(record):
 return record["budget"] - record["total"]

record = {"budget": 2000, "total": 0}
h1 = add_expense(record, "coffee", 5)
h2 = add_expense(record, "mrt", 2)
print("history length:", len(h1), len(h2))
print(average_expense([5, 2, 8]))
print(monthly_summary(record))