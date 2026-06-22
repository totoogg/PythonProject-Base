from pydantic import BaseModel, EmailStr

class EmployeesBase(BaseModel):
    full_name: str
    email: EmailStr

class EmployeesCreate(EmployeesBase):
    pass

class Employees(EmployeesBase):
    id: int