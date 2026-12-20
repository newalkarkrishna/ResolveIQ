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
     
    if any (word in description for word in ["wi-fi","wifi","internet","network","router"]):
        return "Network"
    
    elif any(word in description for word in["slow","hang","lag","freeze"]):
        return "Performance"

    elif any(word in description for word in["login","password","account"]):
        return "Authetication"

    elif any(word in description for word in ["printer","keyboard","mouse","monitor"]):
        return "Hardware"
    
    elif any(word in description for word in["application","software","crash","error"]):
        return "Software"

    else:
        return "Other"    
    
def suggest_solution(category):
    if category == "Network":
        return "Check your wi-fi connection and restart your router."
    elif category == "performance":
        return "Close unnecessary applications and restart your computer."
    elif category == "Authentication":
        return "Check your username and password."
    elif category == "Software":
        return "Update the application , check for errors,and reinstall if needed."
    elif category == "Hardware":
        return "Check your hardware connection and restart your device."
    else:
        return "Please provide more details about your issue."
     