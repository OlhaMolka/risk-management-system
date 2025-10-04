from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from datetime import date

app = FastAPI(title="Risk Management System")

# Модель проекту
class Project(BaseModel):
    id: int
    name: str
    description: str

# Модель ризику
class Risk(BaseModel):
    id: int
    project_id: int
    title: str
    category: str
    level: str
    probability: float
    impact: float
    status: str
    owner: str
    due_date: date
    description: str

# Тестові дані
projects = [
    Project(id=1, name="Проєкт А", description="Тестовий банківський проєкт"),
    Project(id=2, name="Проєкт Б", description="Ще один проєкт")
]

risks = []

# Маршрути для проектів
@app.get("/api/projects", response_model=List[Project])
def get_projects():
    return projects

# Маршрути для ризиків
@app.get("/api/risks", response_model=List[Risk])
def get_risks(project_id: int = None):
    if project_id:
        return [risk for risk in risks if risk.project_id == project_id]
    return risks

@app.post("/api/risks", response_model=Risk)
def create_risk(risk: Risk):
    risks.append(risk)
    return risk