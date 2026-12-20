# Machine Learning Based Network Intrusion Detection System

## Project Overview

The **Machine Learning Based Network Intrusion Detection System** is a web-based application that analyzes network traffic and classifies it as **Normal** or **Attack** using Machine Learning algorithms.

The system uses the NSL-KDD dataset and provides an interactive dashboard where users can upload datasets, select machine learning models, view prediction results, and evaluate model performance.

## Features

- Upload network traffic datasets in CSV format.
- Detect normal and malicious network traffic.
- Support for four Machine Learning algorithms.
- Display prediction results through an interactive dashboard.
- Show Normal and Attack traffic statistics.
- Evaluate models using Accuracy, Precision, Recall, and F1-Score.
- Compare the performance of all four ML models.
- Display prediction records in a results table.
- Save prediction history in a Microsoft SQL Server database.
- View the latest 10 analysis records.

## Machine Learning Algorithms

1. Decision Tree
2. Random Forest
3. K-Nearest Neighbors (KNN)
4. Support Vector Machine (SVM)

## Technologies Used

**Programming Language**
- Python 3.13

**Machine Learning**
- Scikit-learn
- Pandas
- NumPy
- Joblib

**Backend**
- Django

**Frontend**
- HTML
- CSS
- JavaScript
- Bootstrap
- Chart.js

**Database**
- Microsoft SQL Server 2022
- Django ORM

**Development Tools**
- Visual Studio Code
- Google Colab
- Git and GitHub
- Git LFS

## Dataset

The project uses the **NSL-KDD dataset**, which contains network traffic records used for intrusion detection research.

The application processes uploaded CSV datasets and classifies network traffic into two categories:

- Normal
- Attack

## Project Structure

```text
Network-Intrusion-Detection-System/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── detector/
│   ├── migrations/
│   ├── templates/
│   │   └── detector/
│   │       └── home.html
│   ├── ml_service.py
│   ├── models.py
│   ├── views.py
│   └── urls.py
│
├── ml_models/
│   ├── decision_tree.pkl
│   ├── random_forest.pkl
│   ├── knn.pkl
│   ├── svm.pkl
│   ├── scaler.pkl
│   └── feature_columns.pkl
│
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/salmantariq276/Network-Intrusion-Detection-System.git
```

```bash
cd Network-Intrusion-Detection-System
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Microsoft SQL Server

The project uses Microsoft SQL Server 2022 as its database.

- Install Microsoft SQL Server 2022.
- Install SQL Server Management Studio (SSMS).
- Configure a SQL Server instance (for example, `.\SQLEXPRESS`).
- Create a database named `NetworkIntrusionDB`.
- Configure the database connection in `config/settings.py`.
- Ensure the required SQL Server ODBC driver is installed.

### 5. Apply Database Migrations

```bash
python manage.py migrate
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

## Model Evaluation Metrics

The system evaluates machine learning models using the following metrics:

- **Accuracy:** Measures the overall proportion of correct predictions.
- **Precision:** Measures how many predicted attacks were actually attacks.
- **Recall:** Measures how many actual attacks were correctly identified.
- **F1-Score:** Represents the balance between precision and recall.

## Model Storage

The trained Machine Learning models are stored as `.pkl` files in the `ml_models/` directory.

Git Large File Storage (Git LFS) is used to manage large model files that exceed GitHub's regular file size limit.

## Project Status

Machine Learning model training, Django web application development, SQL Server database integration, prediction functionality, model comparison, and prediction history have been implemented.

## Author

**Salman Tariq**

GitHub: [salmantariq276](https://github.com/salmantariq276)

GitHub Repository: [Network-Intrusion-Detection-System](https://github.com/salmantariq276/Network-Intrusion-Detection-System)
