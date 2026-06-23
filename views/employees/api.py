from fastapi import APIRouter, HTTPException, status
from .crud import storage
from .schemas import Employees, EmployeesCreate

router = APIRouter(prefix="/employees", tags=["Employees"])

@router.get("", response_model=list[Employees])
def get_employees_list() -> list[Employees]:
    return storage.get_employees_list()

@router.get("/{employee_id}", response_model=Employees,
            responses=status.HTTP_404_NOT_FOUND: {
    "description": "Employee not found", "content": {
    "application/json": {
        "schema": {
            "title": "Not found",
            "type": "object",
            "properties": {
                "detail": {
                    "title": "Not found",
                    "type": "string",
                    "example": "Cound not exist"
                },
            },
        }
    }
} })
def get_employee_by_id(employee_id: int) -> Employees:
    employee = storage.get_employee_by_id(employee_id = employee_id)
    if employee is not None:
        return  employee
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail=f"Employee {employee_id} not found",)

@router.post("", response_model=Employees, )
def create_employee(employee: EmployeesCreate) -> Employees:
    return storage.add_employee(employee = employee)

@router.delete("/{employee_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_employee(employee_id: int) -> Employees:
    return storage.delete_employee(employee_id = employee_id)

