from dataclasses import dataclass, field
from typing import Optional
from .schemas import EmployeesCreate, Employees

@dataclass
class EmployeesStorage:
    last_id: int = 0
    employees: dict[int, Employees] = field(default_factory=dict)

    @property
    def next_id(self) -> int:
        self.last_id += 1
        return self.last_id

    def create_employee(self, employee_create: EmployeesCreate) -> Employees:
        employee = Employees(id=self.next_id, **employee_create.model_dump())
        self.employees[employee.id] = employee
        return employee

    def get_employees(self) -> list[Employees]:
        return list(self.employees.values())

    def get_employee_by_id(self, employee_id: int) -> Optional[Employees]:
        return self.employees.get(employee_id)

    def delete_employee(self, employee_id: int) -> None:
        self.employees.pop(employee_id, None)

storage = EmployeesStorage()