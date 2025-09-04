from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.schemas import RegisterUserRequest, PatientRegistrationResponse
from app.database import get_db
import traceback

app = FastAPI()

@app.get("/")
def root():
    return {"message": "FastAPI is running"}

@app.post("/api/Register")
def register_user(request: RegisterUserRequest, db: Session = Depends(get_db)):
    try:
        # Prepare OUT parameter
        db.execute(text("SET @P_MESSAGE = '';"))

        # Call stored procedure
        db.execute(
            text("CALL SP_INSERT_PATIENT_DETAILS(:firstName, :lastName, :dateOfBirth, :gender, :password, :emailAddress, :phoneNumber, :address, :postalCode, :stateProvince, :city, :additionalQ1, :additionalQ2, :additionalQ3, :additionalQ4, :additionalQ5, @P_MESSAGE)"),
            {
                "firstName": request.firstName,
                "lastName": request.lastName,
                "dateOfBirth": request.dateOfBirth,
                "gender": request.gender,
                "password": request.password,
                "emailAddress": request.emailAddress,
                "phoneNumber": request.phoneNumber,
                "address": request.address,
                "postalCode": request.postalCode,
                "stateProvince": request.stateProvince,
                "city": request.city,
                "additionalQ1": request.additionalQ1,
                "additionalQ2": request.additionalQ2,
                "additionalQ3": request.additionalQ3,
                "additionalQ4": request.additionalQ4,
                "additionalQ5": request.additionalQ5,
            },
        )

        # Fetch OUT param
        result = db.execute(text("SELECT @P_MESSAGE;")).fetchone()
        db.commit()

        return {"message": result[0] if result else "Unknown response"}

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))


# ✅ Fetch Patients API
@app.get("/api/GetAllPatients", response_model=list[PatientRegistrationResponse])
def get_patients(db: Session = Depends(get_db)):
    try:
        result = db.execute(text("CALL SP_FETCH_PATIENTS()"))
        rows = result.fetchall()

        if not rows:
            raise HTTPException(status_code=404, detail="No patients found")

        # ✅ Convert DB rows to Pydantic models
        patients = [PatientRegistrationResponse(**dict(row._mapping)) for row in rows]

        return patients  

    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
