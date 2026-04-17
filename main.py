from db import *

init_db()

user_id = 1

print("\n📊 Monthly Spend:")
print(monthly_spend(user_id))

print("\n📊 Category Breakdown:")
print(category_breakdown(user_id))

print("\n📊 Top Expenses:")
print(top_expenses(user_id))