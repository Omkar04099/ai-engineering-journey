from database.session import SessionLocal
from database.models import User, Expense

db = SessionLocal()

try:
    user = db.get(User, 1)

    # print(user.name)
    # for expense in user.expenses:
    #     print(expense.id, expense.title, expense.amount)

    expense = db.get(Expense,1)
    print(expense.user.name)

finally:
    db.close()