Diabetes Prediction Machine Learning App

A machine learning web application that predicts whether a patient is diabetic or non-diabetic based on clinical and health-related features provided by the user.

The machine learning models were trained and evaluated using the dataset available for this project. Several classification algorithms were compared, including Random Forest, Support Vector Machine (SVM), Decision Tree Classifier, and XGBoost.

Among the models evaluated, XGBClassifier achieved the best performance, obtaining an accuracy of 90.91% on the test dataset.

The trained model is integrated into a web application built with FastAPI and Jinja2, allowing users to enter patient information and receive a diabetes prediction through a simple web interface.

🚀 Features
Predict whether a patient is diabetic or non-diabetic
Machine learning-based prediction
XGBoost classification model
Comparison of multiple machine learning algorithms
FastAPI backend
Jinja2 HTML templates
User-friendly web interface
Model inference through a web application
REST API support through FastAPI
🧠 Machine Learning Models

Several classification algorithms were trained and evaluated to determine which model performed best on the dataset.

The models include:

Decision Tree Classifier
Random Forest Classifier
Support Vector Machine (SVM)
XGBoost Classifier

After comparing the models, XGBClassifier performed better than the other tested algorithms.

Model Performance
Model	Performance
Decision Tree Classifier	Evaluated
Random Forest Classifier	Evaluated
Support Vector Machine	Evaluated
XGBClassifier	90.91% Test Accuracy

Best Model: XGBClassifier
Test Accuracy: 90.91%

🏆 XGBoost Model

The final application uses XGBClassifier because it produced the best classification performance among the models tested.

XGBoost is a gradient boosting algorithm that builds an ensemble of decision trees sequentially, with each tree attempting to improve the errors made by previous trees.

The trained XGBoost model is saved and loaded by the FastAPI application when making predictions.

🌐 Web Application

The machine learning model is deployed through a web application developed using:

FastAPI – Backend/API framework
Jinja2 – HTML template rendering
Python – Machine learning and backend development
XGBoost – Final prediction model

The application allows a user to enter the required patient information through a web form.

The submitted information is passed to the trained machine learning model, which returns a prediction.

Prediction

The application provides a prediction indicating whether the patient is:

Diabetic
Non-Diabetic
🏗️ Technologies Used
Machine Learning
Python
Pandas
NumPy
Scikit-learn
XGBoost
Web Development
FastAPI
Jinja2
HTML
CSS
Bootstrap
Development Tools
Git
GitHub
Visual Studio Code
Postman
📁 Project Structure
diabetes-prediction/
│
├── main.py
├── model/
│   └── diabetes_model.pkl
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── images/
│
├── dataset/
│   └── diabetes.csv
│
├── requirements.txt
├── README.md
└── .gitignore

The actual file and folder names may vary depending on your project structure.

⚙️ Installation
1. Clone the Repository
git clone https://github.com/yourusername/diabetes-prediction.git

Navigate into the project directory:

cd diabetes-prediction
2. Create a Virtual Environment
python -m venv env

Activate the environment on Windows:

env\Scripts\activate

On Linux/macOS:

source env/bin/activate
3. Install Dependencies
pip install -r requirements.txt

If you do not have a requirements.txt file yet, install the main dependencies:

pip install fastapi uvicorn jinja2 pandas numpy scikit-learn xgboost python-multipart
▶️ Running the Application

Start the FastAPI application using Uvicorn:

uvicorn main:app --reload

The application will normally be available at:

http://127.0.0.1:8000

Open the address in your web browser to access the diabetes prediction application.

🔌 API Documentation

FastAPI automatically generates interactive API documentation.

After starting the application, visit:

http://127.0.0.1:8000/docs

You can use the Swagger interface to test the prediction endpoint.

FastAPI also provides an alternative documentation interface at:

http://127.0.0.1:8000/redoc
🔄 How the Application Works
Patient Information
        │
        ▼
   Web Form
        │
        ▼
     FastAPI
        │
        ▼
 Data Preprocessing
        │
        ▼
 XGBClassifier Model
        │
        ▼
   Prediction
        │
        ▼
Diabetic / Non-Diabetic
📊 Model Evaluation

The dataset was divided into training and testing data.

The models were trained using the training dataset and evaluated against previously unseen test data.

The XGBClassifier achieved a test accuracy of 90.91%, making it the best-performing model among the algorithms evaluated for this project.

Accuracy was calculated using:

Accuracy = Correct Predictions / Total Predictions

Additional evaluation metrics such as precision, recall, F1-score, and confusion matrix can also be used to further evaluate the classification model.

🔮 Future Improvements

Possible improvements to the application include:

Add user authentication
Add prediction history
Store patient predictions in a database
Add additional model evaluation metrics
Display prediction probability
Add data visualization
Improve the user interface
Deploy the application to a cloud platform
Add model monitoring
Retrain the model with a larger and more diverse dataset
