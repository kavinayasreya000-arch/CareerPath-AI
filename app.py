import os
from pathlib import Path

from flask import Flask, render_template, request
import joblib
import pandas as pd

from skill_gap import analyze_skill_gap
from career_explainer import explain_prediction


# ==========================================
# 1. CREATE FLASK APPLICATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates")
)

app.config["DEBUG"] = False

app.config["MAX_CONTENT_LENGTH"] = 16 * 1024

PUBLIC_DEMO = True


# ==========================================
# 2. LOAD MACHINE LEARNING MODEL
# ==========================================

MODEL_PATH = BASE_DIR / "model" / "career_model.pkl"

if not MODEL_PATH.exists():
    raise FileNotFoundError(
        "Trained model not found. "
        "Run generate_demo_dataset.py and train_model.py first."
    )

model_data = joblib.load(MODEL_PATH)

model = model_data["model"]
features = model_data["features"]

print("CareerPath AI model loaded successfully.")
print("Public demo mode enabled.")
print("Model type:", type(model).__name__)
print("Supported careers:", list(model.classes_))


# ==========================================
# 3. TEMPLATE SETTINGS
# ==========================================

@app.context_processor
def inject_public_demo():
    return {
        "public_demo": PUBLIC_DEMO
    }


# ==========================================
# 4. RESPONSE SECURITY HEADERS
# ==========================================

@app.after_request
def add_response_headers(response):

    response.headers["Cache-Control"] = (
        "no-cache, no-store, must-revalidate"
    )

    response.headers["Pragma"] = "no-cache"

    response.headers["Expires"] = "0"

    response.headers["X-Content-Type-Options"] = "nosniff"

    response.headers["X-Frame-Options"] = "DENY"

    response.headers["Referrer-Policy"] = "no-referrer"

    return response


# ==========================================
# 5. CAREER INFORMATION
# ==========================================

career_details = {

    "Software Developer": {

        "overview": (
            "Develop software applications and solve real-world "
            "problems using programming languages."
        ),

        "skills": [
            "Python",
            "Java",
            "Programming",
            "Problem Solving",
            "HTML and CSS"
        ],

        "improve": [
            "Data Structures",
            "Algorithms",
            "Web Development",
            "Object-Oriented Programming"
        ],

        "courses": [
            "Python Programming",
            "Full Stack Development",
            "Java Programming",
            "Data Structures and Algorithms"
        ],

        "roadmap": {

            "beginner": [
                "Learn programming basics",
                "Understand Python or Java",
                "Practice basic coding problems"
            ],

            "intermediate": [
                "Learn object-oriented programming",
                "Understand databases",
                "Build web applications"
            ],

            "advanced": [
                "Learn data structures and algorithms",
                "Build real-world applications",
                "Create a professional portfolio"
            ]

        },

        "projects": [
            "Calculator Application",
            "Student Management System",
            "Personal Portfolio Website"
        ]

    },


    "Data Analyst": {

        "overview": (
            "Analyze data and convert information into useful "
            "insights for business decision-making."
        ),

        "skills": [
            "Python",
            "Mathematics",
            "Statistics",
            "Data Analysis",
            "SQL"
        ],

        "improve": [
            "SQL",
            "Excel",
            "Power BI",
            "Data Visualization",
            "Statistical Analysis"
        ],

        "courses": [
            "Data Analytics",
            "Python for Data Science",
            "SQL for Beginners",
            "Power BI Fundamentals"
        ],

        "roadmap": {

            "beginner": [
                "Learn Excel fundamentals",
                "Learn basic SQL",
                "Understand Python basics"
            ],

            "intermediate": [
                "Learn Pandas and NumPy",
                "Practice data cleaning",
                "Create Power BI dashboards"
            ],

            "advanced": [
                "Learn advanced SQL",
                "Analyze real-world datasets",
                "Build professional data dashboards"
            ]

        },

        "projects": [
            "Sales Data Analysis",
            "Student Performance Analysis",
            "Customer Data Dashboard"
        ]

    },


    "UI/UX Designer": {

        "overview": (
            "Design attractive and user-friendly websites "
            "and applications by understanding user needs."
        ),

        "skills": [
            "Creativity",
            "Design Thinking",
            "Communication",
            "Visual Design",
            "User Research"
        ],

        "improve": [
            "Figma",
            "Wireframing",
            "Prototyping",
            "User Research",
            "Color Theory"
        ],

        "courses": [
            "UI/UX Design Fundamentals",
            "Figma for Beginners",
            "UX Research Fundamentals",
            "Web Design Basics"
        ],

        "roadmap": {

            "beginner": [
                "Learn UI/UX design fundamentals",
                "Understand color theory",
                "Learn basic Figma"
            ],

            "intermediate": [
                "Practice wireframing",
                "Create interactive prototypes",
                "Learn UX research"
            ],

            "advanced": [
                "Design complete applications",
                "Conduct usability testing",
                "Create a professional design portfolio"
            ]

        },

        "projects": [
            "Mobile App Design",
            "Website Redesign",
            "Food Delivery App Design"
        ]

    },


    "Business Analyst": {

        "overview": (
            "Understand business problems, analyze information "
            "and recommend effective business solutions."
        ),

        "skills": [
            "Communication",
            "Business Knowledge",
            "Analytical Thinking",
            "Problem Solving",
            "Data Analysis"
        ],

        "improve": [
            "Excel",
            "SQL",
            "Problem Solving",
            "Presentation Skills",
            "Requirement Analysis"
        ],

        "courses": [
            "Business Analytics",
            "Business Analysis Fundamentals",
            "Excel for Data Analysis",
            "SQL for Beginners"
        ],

        "roadmap": {

            "beginner": [
                "Learn basic business concepts",
                "Learn Excel fundamentals",
                "Improve communication skills"
            ],

            "intermediate": [
                "Learn SQL",
                "Practice data analysis",
                "Understand requirement analysis"
            ],

            "advanced": [
                "Analyze real-world business case studies",
                "Create professional business reports",
                "Build a professional portfolio"
            ]

        },

        "projects": [
            "Market Research Analysis",
            "Business Performance Report",
            "Customer Feedback Analysis"
        ]

    }

}


# ==========================================
# 6. DEFAULT CAREER DETAILS
# ==========================================

default_details = {

    "overview": (
        "Explore this career and develop the required "
        "professional skills."
    ),

    "skills": [
        "Problem Solving",
        "Communication",
        "Technical Skills"
    ],

    "improve": [
        "Technical Knowledge",
        "Practical Experience",
        "Communication Skills"
    ],

    "courses": [
        "Career Development Course",
        "Problem Solving Fundamentals"
    ],

    "roadmap": {

        "beginner": [
            "Learn career fundamentals",
            "Understand basic concepts"
        ],

        "intermediate": [
            "Practice technical skills",
            "Build small projects"
        ],

        "advanced": [
            "Work on real-world projects",
            "Create a professional portfolio"
        ]

    },

    "projects": [
        "Beginner Practice Project",
        "Personal Portfolio Website"
    ]

}


# ==========================================
# 7. CAREER NAME MATCHING
# ==========================================

def get_career_details(career):

    normalized_career = " ".join(
        str(career).lower().split()
    )

    for career_name, details in career_details.items():

        normalized_name = " ".join(
            career_name.lower().split()
        )

        if normalized_name == normalized_career:
            return career_name, details

    return str(career), default_details


# ==========================================
# 8. PREDICTION CONFIDENCE
# ==========================================

def get_prediction_confidence(input_data, prediction):

    try:

        if not hasattr(model, "predict_proba"):
            return None

        probabilities = model.predict_proba(
            input_data
        )[0]

        classes = list(model.classes_)

        predicted_index = next(
            (
                index
                for index, class_name in enumerate(classes)
                if str(class_name).strip()
                == str(prediction).strip()
            ),
            None
        )

        if predicted_index is None:
            return None

        confidence = float(
            probabilities[predicted_index]
        ) * 100

        return round(confidence, 2)

    except Exception:

        app.logger.warning(
            "Unable to calculate prediction confidence."
        )

        return None


# ==========================================
# 9. TOP THREE CAREER RECOMMENDATIONS
# ==========================================

def get_top_careers(input_data):

    try:

        if not hasattr(model, "predict_proba"):
            return []

        probabilities = model.predict_proba(
            input_data
        )[0]

        rankings = sorted(
            zip(model.classes_, probabilities),
            key=lambda item: item[1],
            reverse=True
        )

        top_careers = []

        for rank, (career, probability) in enumerate(
            rankings[:3],
            start=1
        ):

            top_careers.append({

                "rank": rank,

                "career": str(career),

                "confidence": round(
                    float(probability) * 100,
                    2
                )

            })

        return top_careers

    except Exception:

        app.logger.warning(
            "Unable to calculate top career recommendations."
        )

        return []


# ==========================================
# 10. HOME PAGE
# ==========================================

@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# ==========================================
# 11. CAREER PREDICTION
# ==========================================

@app.route("/predict", methods=["POST"])
def predict():

    try:

        student_data = {}


        # Receive student ratings

        for feature in features:

            value = request.form.get(feature)

            if value is None or value.strip() == "":

                return (
                    f"Missing input: {feature}"
                ), 400


            try:

                rating = int(value)

            except ValueError:

                return (
                    f"Invalid rating for {feature}"
                ), 400


            # Validate ratings from 1 to 5

            if rating < 1 or rating > 5:

                return (
                    f"Rating for {feature} must be "
                    "between 1 and 5."
                ), 400


            student_data[feature] = rating


        # Convert ratings into a DataFrame

        input_data = pd.DataFrame(
            [student_data],
            columns=features
        )


        # Predict recommended career

        prediction = model.predict(
            input_data
        )[0]

        career = str(prediction).strip()


        # Calculate confidence

        confidence = get_prediction_confidence(
            input_data,
            prediction
        )


        # Load career information

        career, details = get_career_details(
            career
        )


        # Calculate top three career recommendations

        top_careers = get_top_careers(
            input_data
        )


        # Personalized skill gap analysis

        skill_gap_results = analyze_skill_gap(
            student_data,
            career
        )


        # Explainable AI analysis

        try:

            career_explanations = explain_prediction(
                model,
                input_data,
                prediction
            )

        except Exception:

            app.logger.warning(
                "Unable to generate career explanation."
            )

            career_explanations = []


        # ======================================
        # PUBLIC DEMO PRIVACY
        # ======================================

        # Assessments are never saved to the database
        # in this deployment version.
        #
        # The save_history form value is intentionally
        # ignored, even if a visitor submits it manually.

        history_saved = False


        # Display the complete results page

        return render_template(

            "result.html",

            career=career,

            details=details,

            confidence=confidence,

            top_careers=top_careers,

            skill_gap_results=skill_gap_results,

            history_saved=history_saved,

            career_explanations=career_explanations

        )


    except Exception:

        app.logger.warning(
            "An error occurred during career prediction."
        )

        return (

            "Something went wrong during career prediction. "
            "Please try again."

        ), 500


# ==========================================
# 12. PREDICTION HISTORY DISABLED
# ==========================================

@app.route("/history")
def history():

    return (

        """
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport"
                  content="width=device-width, initial-scale=1.0">

            <title>CareerPath AI - Public Demo</title>

            <style>

                body {
                    font-family: Arial, sans-serif;
                    background: #f0f4ff;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    min-height: 100vh;
                    margin: 0;
                    padding: 20px;
                    box-sizing: border-box;
                }

                .card {
                    background: white;
                    max-width: 550px;
                    padding: 35px;
                    border-radius: 20px;
                    box-shadow: 0 5px 20px rgba(0,0,0,0.08);
                    text-align: center;
                }

                h1 {
                    color: #4338ca;
                }

                p {
                    color: #526078;
                    line-height: 1.7;
                }

                a {
                    display: inline-block;
                    background: #4f46e5;
                    color: white;
                    padding: 14px 25px;
                    border-radius: 8px;
                    text-decoration: none;
                    margin-top: 15px;
                }

            </style>

        </head>

        <body>

            <div class="card">

                <h1>🔒 Prediction History Disabled</h1>

                <p>
                    Prediction history is unavailable in the
                    public demonstration version of CareerPath AI.
                </p>

                <p>
                    Your assessment is not saved by this
                    application.
                </p>

                <a href="/">Return to Career Assessment</a>

            </div>

        </body>
        </html>
        """

    ), 403


# ==========================================
# 13. HEALTH CHECK FOR HOSTING
# ==========================================

@app.route("/health")
def health():

    return {

        "status": "healthy",

        "application": "CareerPath AI",

        "mode": "public_demo"

    }, 200


# ==========================================
# 14. REQUEST SIZE ERROR
# ==========================================

@app.errorhandler(413)
def request_too_large(error):

    return "Request is too large.", 413


# ==========================================
# 15. RUN FLASK APPLICATION LOCALLY
# ==========================================

if __name__ == "__main__":

    port = int(
        os.environ.get("PORT", "5002")
    )

    app.run(

        host="127.0.0.1",

        port=port,

        debug=False,

        use_reloader=False

    )