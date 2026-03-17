from fastapi import FastAPI, status
from pydantic  import BaseModel
from fastapi import HTTPException
app= FastAPI()
employees=[
  { "id": 1, "name": "Ravi", "department": "HR", "salary": 30000, "experience": 2 },
  { "id": 2, "name": "Meena", "department": "IT", "salary": 50000, "experience": 5 },
  { "id": 3, "name": "Karthik", "department": "Finance", "salary": 45000, "experience": 4 },
  { "id": 4, "name": "Suresh", "department": "IT", "salary": 60000, "experience": 6 },
  { "id": 5, "name": "Anitha", "department": "HR", "salary": 35000, "experience": 3 },
  { "id": 6, "name": "Vikram", "department": "Finance", "salary": 48000, "experience": 5 },
  { "id": 7, "name": "Divya", "department": "IT", "salary": 52000, "experience": 4 }
]
# get all employees
@app.get('/employees')
async def get_employees():
    return employees

@app.get('/employee/{employee_id}')
async def get_employee(employee_id : int):
    for employee in employees:
        if employee['id']== employee_id:
            return employee
    
    return {'code': status.HTTP_404_NOT_FOUND, 'message':'Employee Not Found'}

@app.delete('/employee-delete/{employee_id}')
async def employee_delete(employee_id : int):
     for employee in employees:
        if employee['id']== employee_id:
             employees.remove(employee)
             return{'Code' : status.HTTP_200_OK, 'Message' : 'Employee delete Successfully'}
        
     return {'code': status.HTTP_404_NOT_FOUND, 'message':'Employee Not Found'}

from pydantic import BaseModel

class EmployeeUpdate(BaseModel):
    name: str
    department: str
    salary: int
    experience: int
@app.patch('/employee-update/{employee_id}')
async def employee_update(employee_id : int ,employee_detail : EmployeeUpdate)->dict:
    for empolyee in employees:
        if empolyee['id']== employee_id:
            empolyee['name']= employee_detail.name
            empolyee['department']= employee_detail.department
            empolyee['salary']= employee_detail.salary
            empolyee['experience']= employee_detail.experience

            return empolyee
    raise HTTPException(status_code=404, detail="Employee not found") 

class CreateModel(BaseModel):
    id: int
    name: str
    department: str
    salary: int
    experience: int
@app.post('/craete-employee')
async def create_employee(create_employee : CreateModel):
    employees.append(create_employee.dict())
    return {
        'Code' : status.HTTP_201_CREATED,
        'Message':'Employee Created',
        'data' :create_employee}