from fastapi import FastAPI, Query
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
import numpy as np


app = FastAPI(title="Iris Decision Tree Classifier")

iris = load_iris()
model = DecisionTreeClassifier(random_state=42)
model.fit(iris.data, iris.target)
class_names = ["setosa", "versicolor", "virginica"]


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/predict")
async def predict(
    sl: float = Query(..., description="Sepal length"),
    sw: float = Query(..., description="Sepal width"),
    pl: float = Query(..., description="Petal length"),
    pw: float = Query(..., description="Petal width"),
):
    features = np.array([[sl, sw, pl, pw]])
    pred = int(model.predict(features)[0])
    return {"prediction": pred, "class_name": class_names[pred]}
