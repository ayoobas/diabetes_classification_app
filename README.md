# Diabetes Prediction Machine Learning App

A machine learning-powered web application that predicts whether a patient is diabetic or non-diabetic based on clinical and health-related features provided by the user.

Several machine learning classification algorithms were trained and evaluated using the project dataset, including Random Forest, Support Vector Machine (SVM), Decision Tree Classifier, and XGBoost.

Among the models evaluated, **XGBClassifier achieved the best performance, obtaining an accuracy of 90.91% on the test dataset.**

The trained model is integrated into a web application built with FastAPI and Jinja2, allowing users to enter patient information and receive diabetes predictions through a user-friendly web interface.

The application is containerized using Docker and deployed on Amazon Web Services (AWS), ensuring consistent application execution, simplified deployment, portability, and remote accessibility.

## 🚀 Features

- Diabetes classification based on patient health indicators
- Machine learning-powered prediction
- XGBoost classification model
- Comparison of multiple machine learning algorithms
- FastAPI backend
- Jinja2 HTML templates
- User-friendly web interface
- Real-time model inference
- REST API support through FastAPI
- Interactive Swagger API documentation
- Docker containerization
- AWS cloud deployment
- Portable and reproducible application environment

## 🧠 Machine Learning Models

Several classification algorithms were trained and evaluated to determine which model performed best on the dataset.

The models include:

- Decision Tree Classifier
- Random Forest Classifier
- Support Vector Machine (SVM)
- XGBoost Classifier

After comparing the models, XGBClassifier achieved the best classification performance.

### Model Performance

| Model | Performance |
|---|---|
| Decision Tree Classifier | Evaluated |
| Random Forest Classifier | Evaluated |
| Support Vector Machine | Evaluated |
| XGBClassifier | 90.91% Test Accuracy |

**Best Model:** XGBClassifier

**Test Accuracy:** 90.91%

## 🏆 XGBoost Model

The final application uses XGBClassifier because it produced the best classification performance among the models tested.

XGBoost is a gradient boosting algorithm that builds an ensemble of decision trees sequentially, with each tree attempting to improve the errors made by previous trees.

The trained XGBoost model is saved and loaded by the FastAPI application to perform predictions.

## 🌐 Web Application

The machine learning model is integrated into a web application developed using:

- **FastAPI:** Backend and REST API development.
- **Jinja2:** Dynamic HTML template rendering.
- **Python:** Machine learning and backend development.
- **XGBoost:** Final prediction model.
- **Bootstrap:** Responsive user interface design.

The application allows users to enter the required patient information through a web form. The submitted information is processed and passed to the trained machine learning model, which returns a classification result.

### Prediction

The application provides one of the following predictions:

- Diabetic
- Non-Diabetic

## 🐳 Docker Containerization

The FastAPI application is containerized using Docker to provide a consistent and portable execution environment.

Docker packages the application source code, trained machine learning model, dependencies, and runtime environment into a container image.

### Benefits of Docker Containerization

- Consistent development and production environments
- Simplified application deployment
- Dependency isolation
- Improved application portability
- Reproducible execution environment
- Easier application maintenance and updates
- Reduced environment configuration issues

## ☁️ AWS Cloud Deployment

The Dockerized FastAPI application is deployed on Amazon Web Services (AWS), making the machine learning application accessible remotely through the internet.

The deployment demonstrates the integration of machine learning, backend development, containerization, and cloud computing.

### Deployment Architecture

User / Client Browser

↓

AWS Cloud Infrastructure

↓

Docker Container

↓

FastAPI Application

↓

Data Preprocessing

↓

Trained XGBoost Model

↓

Diabetes Prediction

### Cloud Deployment Benefits

- Remote application accessibility
- Simplified application updates
- Cloud-based application hosting
- Consistent containerized execution
- Infrastructure scalability potential
- Reduced dependency on local development environments

## 🏗️ Technologies Used

### Machine Learning

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost

### Web Development

- FastAPI
- Jinja2
- HTML
- CSS
- Bootstrap
- Uvicorn

### Cloud Computing and DevOps

- Docker
- Amazon Web Services (AWS)
- Containerized Application Deployment

### Development Tools

- Git
- GitHub
- Visual Studio Code
- Postman

## 📁 Project Structure

Illustrative project structure:

    diabetes_classification_app/
    │
    ├── main.py
    ├── model/
    │   └── diabetes_model.pkl
    ├── templates/
    │   ├── index.html
    │   └── result.html
    ├── static/
    │   ├── css/
    │   │   └── style.css
    │   └── images/
    ├── dataset/
    │   └── diabetes.csv
    ├── Dockerfile
    ├── requirements.txt
    ├── README.md
    └── .gitignore

The actual file and folder names may vary depending on the project structure.

## ⚙️ Installation

### 1. Clone the Repository

    git clone https://github.com/ayo163/diabetes_classification_app.git

Navigate into the project directory:

    cd diabetes_classification_app

### 2. Create a Virtual Environment

    python -m venv env

Activate the environment on Windows:

    env\Scripts\activate

On Linux/macOS:

    source env/bin/activate

### 3. Install Dependencies

    pip install -r requirements.txt

## ▶️ Running the Application Locally

Start the FastAPI application using Uvicorn:

    uvicorn main:app --reload

Open the application in your browser:

    http://127.0.0.1:8000

## 🐳 Running the Application with Docker

Ensure Docker is installed and running on your system.

### 1. Build the Docker Image

    docker build -t diabetes-prediction-app .

### 2. Run the Docker Container

    docker run -d -p 8000:8000 --name diabetes-container diabetes-prediction-app

### 3. Verify the Running Container

    docker ps

### 4. View Application Logs

    docker logs -f diabetes-container

### 5. Access the Application

    http://localhost:8000

### 6. Stop the Container

    docker stop diabetes-container

## ☁️ Deploying the Dockerized Application on AWS

The following is an example deployment workflow using an AWS EC2 instance.

1. Launch and configure an AWS EC2 instance.
2. Configure the security group to allow the required application traffic.
3. Connect to the EC2 instance using SSH.
4. Install Docker on the instance.
5. Transfer or pull the application Docker image.
6. Run the Docker container.
7. Verify that the application is running successfully.
8. Access the application using the EC2 public IP address or configured domain name.

Example container deployment command:

    docker run -d \
      --restart unless-stopped \
      -p 8000:8000 \
      --name diabetes-container \
      diabetes-prediction-app

Example application URL:

    http://YOUR_EC2_PUBLIC_IP:8000

For production environments, HTTPS and a reverse proxy such as Nginx are recommended.

## 🔌 API Documentation

FastAPI automatically generates interactive API documentation.

### Swagger UI

    http://127.0.0.1:8000/docs

### ReDoc

    http://127.0.0.1:8000/redoc

These interfaces allow developers to explore and test available API endpoints.

For the cloud-deployed application, replace the local address with the deployed application URL.

## 🔄 How the Application Works

1. The user enters patient health information through the web interface.
2. FastAPI receives the submitted information.
3. The input data is preprocessed into the format required by the trained model.
4. The XGBClassifier processes the input features.
5. The model generates a classification result.
6. The prediction is displayed through the web interface.

## 📊 Model Evaluation

The dataset was divided into training and testing data.

The models were trained using the training dataset and evaluated against previously unseen test data.

XGBClassifier achieved a test accuracy of **90.91%**, making it the best-performing model among the algorithms evaluated for this project.

Accuracy was calculated using:

    Accuracy = Correct Predictions / Total Predictions

Additional evaluation metrics that can be used to further assess the classification model include:

- Precision
- Recall
- F1-score
- Confusion matrix
- ROC-AUC score

## 🎯 Project Achievements

- Developed a machine learning-powered diabetes classification application.
- Trained and evaluated four machine learning classification algorithms.
- Achieved 90.91% test accuracy using XGBClassifier.
- Integrated the trained machine learning model with FastAPI.
- Developed a user-friendly web interface using Jinja2.
- Containerized the application using Docker.
- Successfully deployed the containerized application on AWS.
- Demonstrated an end-to-end machine learning development and deployment workflow.

## 🔮 Future Improvements

- Add user authentication.
- Add prediction history.
- Integrate a database for prediction management.
- Add additional model evaluation metrics.
- Display prediction probabilities.
- Add interactive data visualization.
- Improve the user interface.
- Implement CI/CD pipelines using GitHub Actions.
- Implement automated model monitoring.
- Introduce automated model retraining.
- Configure cloud-based monitoring and logging.
- Implement HTTPS and enhanced application security where not already configured.
- Retrain the model using a larger and more diverse dataset.

## ⚠️ Disclaimer

This application is developed for educational and machine learning demonstration purposes. Its predictions should not be considered a medical diagnosis or a substitute for professional medical advice.

## 👨‍💻 Author

**AI/ML Engineer & Django Developer**

Specializing in Machine Learning, Agentic AI, Generative AI, FastAPI, Django, Docker, and AWS Cloud Deployment.

**GitHub:** https://github.com/ayo163