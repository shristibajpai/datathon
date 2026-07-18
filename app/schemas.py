from pydantic import BaseModel

class CrimeResponse(BaseModel):
    id: int
    crime_code: str
    crime_name: str

    class Config:
        from_attributes = True