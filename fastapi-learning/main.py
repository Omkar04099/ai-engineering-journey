from fastapi import FastAPI,status,HTTPException,Depends
from pydantic import BaseModel, Field, field_validator, ConfigDict
from database.dependencies import get_db
from sqlalchemy.orm import Session
from sqlalchemy import select
from database.models import Expense, User

class ExpenseCreate(BaseModel):
    title:str
    amount:float = Field(gt=0)
    category:str

    @field_validator("amount",mode="before")
    @classmethod
    def validate_amount(cls,value):
        if isinstance(value,str):
            value = value.replace("₹","").strip()
        return value
        
    @field_validator("title")
    @classmethod
    def validate_title(cls,value):
        value = value.strip()
        if not value:
            raise ValueError("title cannot be empty")
        return value

        

    @field_validator("category")
    @classmethod
    def validate_category(cls,value):
        value = value.strip()

        if not value:
            raise ValueError("category cannot be empty")
        
        value = value.lower()
        return value

class ExpenseResponse(BaseModel):
    model_config = ConfigDict(from_attributes = True)
    id:int
    title:str
    amount:float
    category:str

class ExpenseUpdate(BaseModel):
    title: str | None = None
    amount: float | None = Field(default=None,gt=0)
    category: str | None = None

    @field_validator("title","amount","category",mode="before")
    @classmethod
    def reject_null(cls,value):
        if value is None:
            raise ValueError("Field cannot be null")
        return value
    
    @field_validator("amount", mode="before")
    @classmethod
    def validate_amount(cls, value):
        if isinstance(value, str):
            value = value.replace("₹", "").strip()
        return value
    
    @field_validator("title")
    @classmethod
    def validate_title(cls,value):
        value = value.strip()
        if not value:
            raise ValueError("title cannot be empty")
        return value

    @field_validator("category")
    @classmethod
    def validate_category(cls,value):
        value = value.strip()
        if not value:
            raise ValueError("category cannot be empty")
        return value.lower()

app = FastAPI()

@app.post(
    "/expenses",
    status_code=status.HTTP_201_CREATED,
    response_model=ExpenseResponse
)
def create_exp(
    expense: ExpenseCreate,
    db: Session = Depends(get_db)
):
    user = db.get(User, 1)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    new_expense = Expense(**expense.model_dump())
    new_expense.user = user

    db.add(new_expense)
    db.commit()

    return new_expense
    

@app.get("/expenses",response_model=list[ExpenseResponse])
def get_expenses(db:Session = Depends(get_db)):
    expense_list = db.scalars(
    select(Expense).order_by(Expense.id)).all()
    return expense_list

@app.get("/expenses/{expense_id}",response_model=ExpenseResponse)
def get_expense(expense_id:int, db:Session = Depends(get_db)):
    expense = db.scalar(select(Expense).where(Expense.id == expense_id))
    if expense is None: 
        raise HTTPException(
        status_code= status.HTTP_404_NOT_FOUND,
        detail="Expense not found"
        )
    return expense
    

@app.put("/expenses/{expense_id}",response_model=ExpenseResponse)
def edit_expense(expense_id:int,exp:ExpenseCreate,db:Session=Depends(get_db)):
    expense = db.get(Expense,expense_id)
    if not expense:
        raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"expense not found for {expense_id}"
        )
    expense.title = exp.title
    expense.amount = exp.amount
    expense.category = exp.category
    
    db.commit()
    return expense
    
    
@app.patch("/expenses/{expense_id}",response_model=ExpenseResponse)
def update_exp(exp:ExpenseUpdate,expense_id:int, db:Session = Depends(get_db)):
    expense = db.get(Expense, expense_id)
    if not expense:
        raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"expense not found for {expense_id}"
        )
    patched_exp = exp.model_dump(exclude_unset=True)
    if not patched_exp:
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = "Please provide at least 1 field to update"
        )
    for attribute in patched_exp:
        setattr(expense, attribute, patched_exp[attribute])
    db.commit()
    return expense
    

@app.delete("/expenses/{expense_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_expense(expense_id:int, db:Session = Depends(get_db)):
    expense = db.get(Expense, expense_id)
    if not expense:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail=f"expense not found for {expense_id}"
        )
    db.delete(expense)
    db.commit()

@app.get("/")
def home():
    return {"message":"Welcome to my first FastAPI application"}

@app.get("/about")
def about():
    return {
        "project":"FastAPI Learning", 
        "developer":"Omkar", 
        "purpose":"Learning backend development"
    }

  