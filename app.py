from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Default configuration
config = {
    "weekly_capacity": 40,
    "near_threshold": 80
}


class ConfigUpdate(BaseModel):
    weekly_capacity: float
    near_threshold: int


@app.post("/config")
def update_config(new_config: ConfigUpdate):
    config["weekly_capacity"] = new_config.weekly_capacity
    config["near_threshold"] = new_config.near_threshold

    return {
        "message": "Configuration updated",
        "weekly_capacity": config["weekly_capacity"],
        "near_threshold": config["near_threshold"]
    }


@app.get("/detect_overload")
def detect_overload(tasks: str):

    task_hours = [float(t) for t in tasks.split(",")]
    total_workload = sum(task_hours)

    weekly_capacity = config["weekly_capacity"]
    threshold = config["near_threshold"]

    load_percentage = (total_workload / weekly_capacity) * 100

    if load_percentage < threshold:
        status = "Not overloaded"
    elif load_percentage <= 100:
        status = "Near overload"
    else:
        status = "Overloaded"

    return {
        "total_workload": total_workload,
        "weekly_capacity": weekly_capacity,
        "load_percentage": round(load_percentage, 2),
        "status": status
    }
