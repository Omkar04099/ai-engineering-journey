from sqlalchemy.orm import Mapped,mapped_column
from database.base import Base
from decimal import Decimal
from sqlalchemy import Numeric,Text

class Expense(Base):
    __tablename__ = "expenses"
    id:Mapped[int] = mapped_column(primary_key=True)
    title:Mapped[str] = mapped_column(Text)
    amount:Mapped[Decimal] = mapped_column(Numeric)
    category:Mapped[str] = mapped_column(Text)