import pickle
import numpy as np
from fastapi import FastAPI, Request, Form
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

app = FastAPI()

# Setup Jinja2 templates directory
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Load model at startup
with open("model/diabetes.pkl", "rb") as file:
    model = pickle.load(file)


# Route 1: Render the homepage form
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    # return templates.TemplateResponse("index.html", {"request": request, "result": None})
    return templates.TemplateResponse(request=request,  name="index.html", context={"result": None}
    )

# Route 2: Receive form data, make prediction, and render result
@app.post("/predict", response_class=HTMLResponse)
def predict(
    request: Request,
    pregnancies: float = Form(...),
    glucose: float = Form(...),
    bloodpressure: float = Form(...),
    skinthickness: float = Form(...),
    insulin: float = Form(...),
    bmi: float = Form(...),
    diabetespedigreefunction: float = Form(...),
    
    age: float = Form(...),
    newbmi: float = Form(...),
    newinsulinscore: float = Form(...),
    newglucose: float = Form(...)
):
    # Construct feature array matching the model's expected inputs
    features = np.array([[pregnancies, glucose, bloodpressure, skinthickness ,insulin, bmi, diabetespedigreefunction, age, newbmi, newinsulinscore, newglucose]])
    
    # Generate prediction
    prediction = model.predict(features)
    print("prediction", prediction[0])
    
    # Map model output to readable text
    if prediction[0] == 0:
        result_text = "The person is predicted to be Non-Diabetic."
    else:
        result_text = "The person is predicted to be Diabetic."
    
    # Return template with prediction result
    return templates.TemplateResponse(
    request=request, 
    name="index.html", 
    context={"result": result_text}
)
