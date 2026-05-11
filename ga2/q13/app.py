from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
from typing import List, Optional

app = FastAPI()

# Allow GET requests from any origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["*"],
)

# Load the student data from the CSV file
try:
    students_df = pd.read_csv("q-fastapi.csv")
except FileNotFoundError:
    students_df = pd.DataFrame(columns=["studentId", "class"])

@app.get("/api")
async def get_students(class_filter: Optional[List[str]] = Query(None, alias="class")):
    """
    Returns a list of students.
    - If no 'class' query parameter is provided, it returns all students.
    - If one or more 'class' query parameters are provided, it returns students matching those classes.
    """
    if class_filter:
        # Filter the DataFrame based on the provided class(es)
        filtered_students = students_df[students_df["class"].isin(class_filter)]
    else:
        # If no class filter is provided, return all students
        filtered_students = students_df

    # Convert the filtered DataFrame to a list of dictionaries
    students_list = filtered_students.to_dict(orient="records")

    return {"students": students_list}

if __name__ == "__main__":
    import uvicorn
    print("Go to http://127.0.0.1:8000/api")
    uvicorn.run(app, host="127.0.0.1", port=8000)
