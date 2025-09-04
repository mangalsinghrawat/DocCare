from pydantic import BaseModel, Field
from typing import Optional
from datetime import date, datetime



class RegisterUserRequest(BaseModel):
    firstName: str 
    lastName: str 
    dateOfBirth: Optional[date] 
    gender: Optional[str] 
    emailAddress: Optional[str] 
    phoneNumber: Optional[str] 
    password: Optional[str] 
    address: Optional[str] 
    city: Optional[str] 
    stateProvince: Optional[str] 
    postalCode: Optional[str] 
    additionalQ1: Optional[str] 
    additionalQ2: Optional[str] 
    additionalQ3: Optional[str] 
    additionalQ4: Optional[str] 
    additionalQ5: Optional[str] 

    class Config:
        populate_by_name = True  # allows API to accept both SP param names and model field names



class PatientRegistrationResponse(BaseModel):
    ID: int = Field(..., alias="ID")
    FIRSTNAME: str = Field(..., alias="FIRST_NAME")
    LASTNAME: str = Field(..., alias="LAST_NAME")
    DATEOFBIRTH: Optional[date] = Field(None, alias="DATE_OF_BIRTH")
    GENDER: Optional[str] = Field(None, alias="GENDER")
    EMAIL: Optional[str] = Field(None, alias="EMAIL")
    MOBILENUMBER: Optional[str] = Field(None, alias="MOBILE_NUMBER")
    ADDRESS: Optional[str] = Field(None, alias="ADDRESS")
    PINCODE: Optional[str] = Field(None, alias="PINCODE")
    STATE: Optional[str] = Field(None, alias="STATE")
    CITY: Optional[str] = Field(None, alias="CITY")
    ADDITIONALQ1: Optional[str] = Field(None, alias="ADDITIONAL_QUES_1")
    ADDITIONALQ2: Optional[str] = Field(None, alias="ADDITIONAL_QUES_2")
    ADDITIONALQ3: Optional[str] = Field(None, alias="ADDITIONAL_QUES_3")
    ADDITIONALQ4: Optional[str] = Field(None, alias="ADDITIONAL_QUES_4")
    ADDITIONALQ5: Optional[str] = Field(None, alias="ADDITIONAL_QUES_5")
    CREATEDAT: Optional[datetime] = Field(None, alias="CREATED_AT")

    class Config:
        populate_by_name = True  # allows FastAPI to accept both DB column names and Python names

