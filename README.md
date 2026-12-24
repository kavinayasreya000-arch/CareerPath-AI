
# CareerPath AI

## Intelligent Career Recommendation and Explainable Skill Gap Analysis System

CareerPath AI is a machine learning-powered web application designed to help students explore potential career paths based on their self-assessed skills and interests.

The application combines career classification, personalized skill gap analysis, explainable AI, interactive visualization and structured learning recommendations.

## Problem Statement

Students often struggle to identify career options that align with their interests and existing skills.

CareerPath AI provides a structured platform for career exploration, helping students understand potential development areas and discover relevant learning resources.

## Key Features

- Machine learning-based career recommendations
- Top three career predictions with estimated probabilities
- Personalized skill gap analysis
- Interactive skill visualization dashboard
- Explainable AI using local sensitivity analysis
- Beginner, intermediate and advanced learning roadmaps
- Recommended courses and practical projects
- SQLite-based optional assessment history
- PDF report export
- Responsive web interface
- Automated application testing

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web application framework |
| Scikit-learn | Machine learning |
| Pandas | Data preprocessing |
| Joblib | Model serialization |
| SQLite | Database management |
| HTML5 | Frontend structure |
| CSS3 | Responsive interface |
| JavaScript | Interactive visualization |
| Unittest | Automated testing |
| Git and GitHub | Version control |

## Supported Career Categories

- Software Developer
- Data Analyst
- UI/UX Designer
- Business Analyst

## Machine Learning Features

The model uses seven self-assessed input features rated from 1 to 5:

1. Programming skills
2. Mathematics skills
3. Communication skills
4. Creativity
5. Analytical thinking
6. Business interest
7. Design interest

## Model Comparison

The following experimental results were obtained using four-fold cross-validation on 19 unique prototype dataset records.

| Model | Accuracy | Balanced Accuracy | Macro F1-score |
|---|---:|---:|---:|
| Random Forest | 95.00% | 96.88% | 0.9583 |
| Logistic Regression | 90.00% | 90.62% | 0.8750 |
| Dummy Baseline | 21.25% | 25.00% | 0.0875 |

Random Forest was retained as the application's classification model based on the preliminary comparison.

These results are based on a small prototype dataset and do not establish real-world prediction accuracy or career suitability.

## Explainable AI

The system performs local sensitivity analysis by increasing or decreasing one assessment rating at a time while keeping all other inputs unchanged.

It measures the resulting change in the predicted career class probability and identifies the three most sensitive input features.

This analysis explains model behaviour rather than proving causal relationships.

## Personalized Skill Gap Analysis

The application compares students' self-assessed skill ratings with predefined suggested targets for each career.

It identifies development areas and provides corresponding improvement suggestions.

The target ratings are illustrative and have not been professionally validated.

## Interactive Skill Dashboard

The dashboard provides a visual comparison between the student's current skill ratings and suggested career targets.

Users can filter skills that meet the target or need further development.

## Prediction History

The application uses SQLite to store assessment records when the user selects the save option.

Each saved record contains:

- Student skill ratings
- Recommended career
- Prediction confidence
- Top three career recommendations
- Assessment date and time

## PDF Report Export

Students can save their complete career assessment using the browser's Print / Save as PDF functionality.

The report includes:

- Career recommendation
- Prediction confidence
- Explainable AI analysis
- Required skills
- Skill gap analysis
- Suggested courses
- Learning roadmap
- Recommended projects

## Project Architecture

    Student Assessment
            |
            v
      Flask Backend
            |
            v
      Input Validation
            |
            v
    Random Forest Model
            |
            v
    Career Recommendation
            |
            +--> Top 3 Career Predictions
            +--> Explainable AI
            +--> Skill Gap Analysis
            +--> Interactive Dashboard
            +--> Learning Roadmap
            +--> Optional SQLite History
            +--> PDF Report Export

## Project Structure

    AI_Student_Career_Recommendation/
    |
    |-- database/
    |-- dataset/
    |-- model/
    |-- templates/
    |   |-- index.html
    |   |-- result.html
    |   |-- skill_gap.html
    |   |-- history.html
    |   |-- career_explanation.html
    |
    |-- app.py
    |-- train_model.py
    |-- compare_models.py
    |-- skill_gap.py
    |-- career_explainer.py
    |-- database_manager.py
    |-- test_app.py
    |-- requirements.txt
    |-- .gitignore
    |-- README.md

## Installation and Local Setup

### 1. Create a virtual environment

    python -m venv venv

### 2. Activate the virtual environment

Windows PowerShell:

    .\venv\Scripts\Activate.ps1

macOS or Linux:

    source venv/bin/activate

### 3. Install dependencies

    pip install -r requirements.txt

### 4. Prepare the dataset

Provide a suitable dataset at:

    dataset/student_career_dataset.csv

Required CSV columns:

    programming,mathematics,communication,creativity,analytical_thinking,business_interest,design_interest,career

### 5. Train the machine learning model

    python train_model.py

### 6. Compare machine learning models

    python compare_models.py

### 7. Initialize the database

    python database_manager.py

### 8. Run the application

    python app.py

### 9. Open the application

    http://127.0.0.1:5002

The dataset and generated model are excluded from version control pending public-sharing review.

A compatible dataset is required to reproduce the model training process.

## Application Testing

The project includes 12 automated application tests.

| Test | Result |
|---|---|
| Homepage | Passed |
| Career prediction | Passed |
| Missing input validation | Passed |
| Invalid rating validation | Passed |
| Invalid text handling | Passed |
| Top three career recommendations | Passed |
| Skill gap analysis | Passed |
| Explainable AI | Passed |
| History page | Passed |
| Database saving | Passed |
| Optional saving | Passed |
| PDF export button | Passed |

Run the automated tests using:

    python test_app.py

### Development Test Results

- Total tests: 12
- Passed: 12
- Failed: 0
- Execution time: 2.552 seconds

Automated tests verify backend behaviour and rendered HTML. Browser interactions and PDF output require separate manual verification.

## Privacy and Limitations

- Assessments are saved only with the user's selection.
- The database is intended for local single-user demonstrations.
- Public deployment requires private user-specific access controls.
- The prototype dataset requires further improvement.
- Model probabilities do not guarantee career suitability.
- Recommended skill targets are predefined guidance.

## Future Enhancements

- Larger real-world student assessment dataset
- Additional career categories
- Improved machine learning evaluation
- Probability calibration
- User authentication
- Private student profiles and assessment history
- Personalized course recommendations
- Secure cloud deployment

## Developer

**Kavinaya Sreya D S**

B.Sc. Computer Science (Artificial Intelligence)

## Project Status

Functional prototype with machine learning integration,
explainable AI, skill gap analysis, database management,
interactive dashboards and automated application testing.

Further dataset collection, real-world validation and
secure deployment are planned.
