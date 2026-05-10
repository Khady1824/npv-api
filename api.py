from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Union
from npv_engine import verify_npv, npv_explained

app = FastAPI(title="NPV Engine API")


class NPVRequest(BaseModel):
    rate: Union[str, float]
    cashflows: List[Union[str, float]]


@app.post("/npv")
def compute_npv(data: NPVRequest):
    return {"npv": verify_npv(data.rate, data.cashflows)}


@app.post("/npv/detailed")
def compute_npv_detailed(data: NPVRequest):
    total, details = npv_explained(data.rate, data.cashflows)
    return {
        "npv": total,
        "details": details
    }
@app.get("/")
def root():
    return {
        "message": "NPV Engine API is running"
    }
