from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

class Issue(BaseModel):
    description:str 

@app.get(path="/")

def home():
    return {"message":"Welcome to ResolveIQ!"}

@app.post("/submit-issue")
def submit_issue(issue:Issue):
    category = detect_category (issue.description)
    solution = suggest_solution(category)
    return {
        "message":"Issue submitted successfully !",
        "issue":issue.description,
        "category" : category,
        "solution": solution
    }

def detect_category (description):
    description = description.lower( )

    if "wi-fi" in description or "internet" in description:
        return "Network"
    
    elif "slow" in description or "hang" in description:
        return "performance"

    elif "login" in description or "password" in description:
        return "Authentication"

    elif "printer" in description: return "Hardware"
        
    else:
        return "other"
    
def suggest_solution(category):
    if category == "Network":
        return "Check your wi-fi connection and restart your router."
    elif category == "performance":
        return "Close unnecessary applications and restart your computer."
    elif category == "Authentication":
        return "Check your username and password."
    elif category == "Hardware":
        return "Check your hardware connection and restart your device."
    else:
        return "Please provide more details about your issue."
     