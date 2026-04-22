from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field
from typing import List

app = FastAPI()

# Models

# Doctor Models
class Doctor(BaseModel):
    id: int
    name: str
    specialization: str
    email: EmailStr
    is_active: bool = True

class DoctorCreate(BaseModel):
    name: str
    specialization: str
    email: EmailStr
    is_active: bool = True

# Patient Models
class Patient(BaseModel):    
    id: int
    name: str
    age: int = Field(gt=0, description="The age must be a positive integer")
    phone: str 

class PatientCreate(BaseModel):
    name: str
    age: int = Field(gt=0, description="The age must be a positive integer")
    phone: str

# Memory Storage

doctors_db = []         
patients_db = []

# API Endpoints

@app.get("/")
def read_root():
    return {"message": "API is running successfully!!"}

# Doctor API
@app.post("/doctors", response_model=Doctor)
def create_doctor(doctor: DoctorCreate):
    new_id = len(doctors_db) + 1
    new_doctor = Doctor(id=new_id, **doctor.model_dump())
    doctors_db.append(new_doctor)
    return new_doctor

@app.get("/doctors", response_model=List[Doctor])
def list_doctors():
    return doctors_db

@app.get("/doctors/{doctor_id}", response_model=Doctor)
def get_doctor(doctor_id: int):
    for doctor in doctors_db:
        if doctor.id == doctor_id:
            return doctor
    
    raise HTTPException(status_code=404, detail="Doctor not found")

#Patient Endpoints

@app.post("/patients", response_model=Patient)
def create_patient(patient: PatientCreate):
    new_id = len(patients_db) + 1
    new_patient = Patient(id=new_id, **patient.model_dump())
    patients_db.append(new_patient)
    return new_patient

@app.get("/patients", response_model=List[Patient])
def list_patients():
    return patients_db

@app.get("/patients/{patient_id}", response_model=Patient)
def get_patient(patient_id: int):
    for patient in patients_db:
        if patient.id == patient_id:
            return patient
    
    raise HTTPException(status_code=404, detail="Patient not found")    