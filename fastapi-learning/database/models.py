from sqlalchemy.orm import Mapped,mapped_column, relationship
from database.base import Base
from decimal import Decimal
from sqlalchemy import Numeric,Text, ForeignKey

class Expense(Base):
    __tablename__ = "expenses"
    id:Mapped[int] = mapped_column(primary_key=True)
    title:Mapped[str] = mapped_column(Text)
    amount:Mapped[Decimal] = mapped_column(Numeric)
    category:Mapped[str] = mapped_column(Text)
    user_id:Mapped[int] = mapped_column(ForeignKey("users.id"))
    user:Mapped["User"] = relationship(back_populates = "expenses")


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(Text, nullable=False)
    expenses: Mapped[list["Expense"]] = relationship (back_populates = "user")