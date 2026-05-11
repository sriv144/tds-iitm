# ELI15 Solution: FastAPI Server for Student Data

Here is a step-by-step guide on how to create the FastAPI server to answer the assignment question. ELI15 means "Explain Like I'm 15," so this will be simple and clear.

### **Step 1: Set Up Your Project**

First, we need a folder to keep our files organized.

1.  Create a folder named `q13` inside the `ga2` directory.
2.  Inside `q13`, create a file named `requirements.txt`.
3.  Inside `q13`, create a file named `app.py`.
4.  Move the `q-fastapi.csv` file into the `q13` folder.

Your folder should look like this:

```
ga2/
└── q13/
    ├── app.py
    ├── q-fastapi.csv
    └── requirements.txt
```

### **Step 2: Install the Necessary Tools**

Your `requirements.txt` file tells Python which packages your project needs.

1.  Open `requirements.txt` and add the following lines:

    ```
    fastapi
    uvicorn
    pandas
    ```

    *   **fastapi**: The web framework we're using to build the API.
    *   **uvicorn**: The server that runs our FastAPI application.
    *   **pandas**: A powerful library that makes it easy to work with data from CSV files.

2.  Open your terminal or command prompt, navigate to the `ga2/q13` directory, and run this command to install the packages:

    ```bash
    pip install -r requirements.txt
    ```

### **Step 3: Write the Server Code**

This is where we build the actual API. Open your `app.py` file and add the following code. I've added comments to explain what each part does.

```python
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
from typing import List, Optional

# Create an instance of the FastAPI application
app = FastAPI()

# Enable CORS (Cross-Origin Resource Sharing)
# This allows web pages from any domain to request data from our API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=True,
    allow_methods=["GET"],  # Allow only GET requests
    allow_headers=["*"],
)

# Load the student data from the CSV file into a pandas DataFrame.
# A DataFrame is like a smart spreadsheet for our data.
try:
    students_df = pd.read_csv("q-fastapi.csv")
except FileNotFoundError:
    print("Error: 'q-fastapi.csv' not found. Make sure it's in the same directory.")
    students_df = pd.DataFrame(columns=["studentId", "class"])

# Define our API endpoint
@app.get("/api")
async def get_students(class_filter: Optional[List[str]] = Query(None, alias="class")):
    """
    This function handles requests to the /api endpoint.

    - `class_filter`: This is a special parameter that catches all query parameters
      named 'class'. For example, in `/api?class=1A&class=2B`, class_filter will be `['1A', '2B']`.
      If no class is provided, it will be `None`.
    """
    df_to_return = students_df

    # If the user provided one or more classes, filter the data
    if class_filter:
        # This line checks which rows in our 'class' column match the classes provided
        df_to_return = students_df[students_df["class"].isin(class_filter)]

    # Convert our DataFrame into a list of dictionaries (which looks like JSON)
    students_list = df_to_return.to_dict(orient="records")

    # Return the final data in the required format
    return {"students": students_list}

# This part allows you to run the server directly by running `python app.py`
if __name__ == "__main__":
    import uvicorn
    print("Starting server... Go to http://127.0.0.1:8000/api")
    uvicorn.run(app, host="127.0.0.1", port=8000)

```

### **Step 4: Run the Server**

Now that everything is set up, let's start the server.

1.  Make sure you are in the `ga2/q13` directory in your terminal.
2.  Run the following command:

    ```bash
    python -m uvicorn app:app --reload
    ```

    *   `python -m uvicorn app:app`: This tells Python to find and run the `uvicorn` module, loading the `app` object from your `app.py` file. This is a more reliable way to run it than just `uvicorn`.
    *   `--reload`: This is a handy option that automatically restarts the server whenever you save changes to the code.

You should see a message indicating that the server is running, like:

```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

### **Step 5: Test Your API Endpoint**

Your API is now live on your local machine! You can test it using your web browser or a tool like Postman.

*   **To get all students:**
    Open this URL in your browser:
    [http://127.0.0.1:8000/api](http://127.0.0.1:8000/api)

*   **To filter by a single class (e.g., '1A'):**
    Open this URL:
    [http://127.0.0.1:8000/api?class=1A](http://127.0.0.1:8000/api?class=1A)

*   **To filter by multiple classes (e.g., '1A' and '1B'):**
    Open this URL:
    [http://127.0.0.1:8000/api?class=1A&class=1B](http://127.0.0.1:8000/api?class=1A&class=1B)

### **Final Answer for the Grader**

The final API URL endpoint is:

**`http://127.0.0.1:8000/api`**
