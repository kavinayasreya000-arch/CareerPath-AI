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
- Machine learning model comparison
- Reproducible synthetic dataset generation

## Application Screenshots

The following screenshots demonstrate the application using sample assessment ratings.

### 1. Career Assessment Homepage

![Career Assessment Homepage](screenshots/homepage.png)

Students can evaluate their skills and interests using a rating scale from 1 to 5.

### 2. AI Career Recommendation

![AI Career Recommendation](screenshots/recommendation.png)

The application recommends a potential career based on the Random Forest classification model.

### 3. Top Three Career Recommendations

![Top Three Career Recommendations](screenshots/top_careers.png)

Students can explore the three highest-ranked career categories and their estimated prediction probabilities.

### 4. Personalized Skill Gap Analysis

![Personalized Skill Gap Analysis](screenshots/skill_gap.png)

The interactive dashboard compares current skill ratings with suggested career-specific targets.

### 5. Explainable AI Analysis

![Explainable AI Analysis](screenshots/explainable_ai.png)

Local sensitivity analysis identifies the assessment features to which the predicted career probability is most sensitive.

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

## Dataset Information

The project supports both compatible custom datasets and automatically generated synthetic demonstration datasets.

### Original Prototype Dataset

| Property | Value |
|---|---:|
| Original records | 20 |
| Unique records | 19 |
| Duplicate records | 1 |
| Input features | 7 |
| Career categories | 4 |
| Rating scale | 1 to 5 |

### Synthetic Demonstration Dataset

A dataset generator is included to allow developers to reproduce the application without accessing the original dataset.

| Property | Value |
|---|---:|
| Total synthetic profiles | 200 |
| Samples per career | 50 |
| Career categories | 4 |
| Input features | 7 |
| Rating scale | 1 to 5 |
| Random seed | 42 |
| Duplicate input profiles | 0 |
| Missing values | 0 |

The synthetic dataset generator creates balanced student assessment profiles using predefined career-specific rating patterns and randomized variations.

### Generate Demo Dataset

```bash
python generate_demo_dataset.py
```

The generated dataset will be saved at:

```text
dataset/student_career_dataset.csv
```

The generator will not overwrite an existing dataset.

To generate a separate demonstration dataset while preserving the original dataset, use:

```bash
python generate_demo_dataset.py --output dataset/demo_student_career_dataset.csv
```

The training script uses `dataset/student_career_dataset.csv` by default.

### Dataset Disclaimer

The generated dataset contains artificial demonstration profiles and does not contain real student assessment records.

It is intended for educational purposes, application testing and reproducible demonstrations.

Performance obtained from synthetic data must not be interpreted as validated real-world career prediction accuracy.

## Model Comparison

The following experimental results were obtained using four-fold cross-validation on 19 unique records from the original prototype dataset.

| Model | Accuracy | Balanced Accuracy | Macro F1-score |
|---|---:|---:|---:|
| Random Forest | 95.00% | 96.88% | 0.9583 |
| Logistic Regression | 90.00% | 90.62% | 0.8750 |
| Dummy Baseline | 21.25% | 25.00% | 0.0875 |

Random Forest was retained as the application's classification model based on the preliminary comparison.

These results are based on a small prototype dataset and do not establish real-world prediction accuracy or career suitability.

The results above were not obtained using the new 200-record synthetic demonstration dataset.

## Synthetic Dataset Model Evaluation

The Random Forest model was independently trained using the generated demonstration dataset in a fresh copy of the GitHub repository.

| Evaluation Metric | Result |
|---|---:|
| Total synthetic profiles | 200 |
| Training samples | 160 |
| Testing samples | 40 |
| Training accuracy | 100.00% |
| Testing accuracy | 97.50% |
| Balanced accuracy | 97.50% |
| Correct test predictions | 39 |
| Incorrect test predictions | 1 |
| Duplicate records | 0 |
| Missing values | 0 |
| Test profiles matching training profiles | 0 |

### Confusion Matrix

| Actual / Predicted | Business Analyst | Data Analyst | Software Developer | UI/UX Designer |
|---|---:|---:|---:|---:|
| Business Analyst | 10 | 0 | 0 | 0 |
| Data Analyst | 1 | 9 | 0 | 0 |
| Software Developer | 0 | 0 | 10 | 0 |
| UI/UX Designer | 0 | 0 | 0 | 10 |

These results demonstrate successful training and evaluation on rule-generated synthetic profiles.

They do not establish the model's effectiveness for real students or guarantee career suitability.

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

The database is intended for local single-user demonstrations.

## PDF Report Export

Students can save their career assessment using the browser's Print / Save as PDF functionality.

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

```text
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
```

## Project Structure

```text
CareerPath-AI/
|
|-- database/
|   |-- career_history.db
|
|-- dataset/
|   |-- student_career_dataset.csv
|   |-- demo_student_career_dataset.csv
|
|-- model/
|   |-- career_model.pkl
|
|-- screenshots/
|   |-- homepage.png
|   |-- recommendation.png
|   |-- top_careers.png
|   |-- skill_gap.png
|   |-- explainable_ai.png
|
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
|-- generate_demo_dataset.py
|-- skill_gap.py
|-- career_explainer.py
|-- database_manager.py
|-- test_app.py
|-- requirements.txt
|-- .gitignore
|-- README.md
```

The database, dataset and model directories contain locally generated files and may not appear immediately after cloning the repository.

## Installation and Local Setup

### 1. Clone the GitHub repository

```bash
git clone https://github.com/kavinayasreya000-arch/CareerPath-AI.git
```

Navigate to the project folder:

```bash
cd CareerPath-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Generate the demonstration dataset

```bash
python generate_demo_dataset.py
```

Alternatively, provide a compatible custom dataset at:

```text
dataset/student_career_dataset.csv
```

Required CSV columns:

```text
programming,mathematics,communication,creativity,analytical_thinking,business_interest,design_interest,career
```

All input feature ratings must be between 1 and 5.

### 6. Train the machine learning model

```bash
python train_model.py
```

This generates the trained model at:

```text
model/career_model.pkl
```

### 7. Compare machine learning models (Optional)

```bash
python compare_models.py
```

This compares Random Forest, Logistic Regression and the Dummy Baseline using cross-validation.

### 8. Initialize the database

```bash
python database_manager.py
```

### 9. Run the application

```bash
python app.py
```

### 10. Open the application

Open the local URL displayed in the terminal.

The default project URL is:

```text
http://127.0.0.1:5002
```

### 11. Stop the application

Press:

```text
Ctrl + C
```

The original dataset, generated CSV files, trained model and local SQLite database are excluded from version control.

The included synthetic dataset generator allows users to generate a compatible dataset and train their own model.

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

```bash
python test_app.py
```

### Automated Test Results

| Test Environment | Total Tests | Passed | Failed | Execution Time |
|---|---:|---:|---:|---:|
| Original prototype model | 12 | 12 | 0 | 2.487 seconds |
| Synthetic demonstration model | 12 | 12 | 0 | 2.402 seconds |

All 12 automated tests passed using both models.

Automated tests verify backend behaviour and rendered HTML. Browser interactions and PDF output require separate manual verification.

Tests should be rerun after retraining the model or modifying the application.

## Repository Reproducibility

The project was verified using a fresh copy downloaded from GitHub and the existing Python virtual environment.

The following operations were completed successfully:

- GitHub repository cloning
- Synthetic dataset generation
- Random Forest model training
- Model serialization and verification
- SQLite database initialization
- Flask application execution
- Career recommendation generation
- Prediction history saving
- Automated application testing

This confirms that the project can be reproduced from the published source code in the tested environment without access to the original dataset.

## Privacy and Limitations

- Assessments are saved only with the user's selection.
- The database is intended for local single-user demonstrations.
- Public deployment requires private user-specific access controls.
- Flask debug mode must be disabled before public deployment.
- The prototype dataset requires further improvement.
- Synthetic data does not represent real student populations.
- Model probabilities do not guarantee career suitability.
- Recommended skill targets are predefined guidance.
- Local sensitivity analysis does not establish causal relationships.
- The application is intended for career exploration and educational purposes.

## Future Enhancements

- Larger real-world student assessment dataset
- Additional career categories
- Improved machine learning evaluation
- Probability calibration
- User authentication
- Private student profiles and assessment history
- Personalized course recommendations
- Secure cloud deployment

## GitHub Repository

https://github.com/kavinayasreya000-arch/CareerPath-AI

## Developer

**Kavinaya Sreya D S**

B.Sc. Computer Science (Artificial Intelligence)

## Project Status

Functional AI and machine learning prototype with career recommendation, explainable AI, skill gap analysis, database management, interactive dashboards, synthetic dataset generation and automated application testing.

The source code is published on GitHub and has been verified through repository cloning, dataset generation, model training and application testing.

Further dataset collection, real-world validation and secure cloud deployment are planned.
