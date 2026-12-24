
from flask import Flask, render_template, request
import joblib
import pandas as pd
import traceback
from pathlib import Path

from skill_gap import analyze_skill_gap
from career_explainer import explain_prediction

from database_manager import (
    save_prediction,
    get_prediction_history
)


# ==========================================
# 1. CREATE FLASK APPLICATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates")
)


# ==========================================
# 2. LOAD MACHINE LEARNING MODEL
# ==========================================

MODEL_PATH = BASE_DIR / "model" / "career_model.pkl"

if not MODEL_PATH.exists():

    raise FileNotFoundError(
        f"Model not found: {MODEL_PATH}"
    )

model_data = joblib.load(MODEL_PATH)

model = model_data["model"]
features = model_data["features"]

print("Project location:", BASE_DIR)
print("Model location:", MODEL_PATH)
print("Features:", features)
print("Model type:", type(model).__name__)
print("Model classes:", model.classes_)
print("Supports predict_proba:", hasattr(model, "predict_proba"))


# ==========================================
# 3. CAREER INFORMATION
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
# 4. DEFAULT CAREER DETAILS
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
# 5. CAREER NAME MATCHING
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
# 6. PREDICTION CONFIDENCE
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
                if str(class_name).strip() == str(prediction).strip()
            ),

            None

        )

        if predicted_index is None:

            raise ValueError(
                "Predicted career was not found in model classes."
            )

        confidence = float(
            probabilities[predicted_index]
        ) * 100

        return round(confidence, 2)

    except Exception:

        print("ERROR calculating confidence:")

        traceback.print_exc()

        return None


# ==========================================
# 7. TOP THREE CAREER RECOMMENDATIONS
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

        print("ERROR calculating top careers:")

        traceback.print_exc()

        return []


# ==========================================
# 8. HOME PAGE
# ==========================================

@app.route("/")
def home():

    return render_template("index.html")


# ==========================================
# 9. CAREER PREDICTION
# ==========================================

@app.route("/predict", methods=["POST"])
def predict():

    print("\n========== NEW PREDICTION ==========")

    try:

        student_data = {}


        # Receive student ratings
        for feature in features:

            value = request.form.get(feature)

            if value is None or value.strip() == "":

                return f"Missing input: {feature}", 400

            try:

                rating = int(value)

            except ValueError:

                return f"Invalid rating for {feature}", 400


            # Validate ratings from 1 to 5
            if rating < 1 or rating > 5:

                return (
                    f"Rating for {feature} must be between 1 and 5."
                ), 400

            student_data[feature] = rating


        # Convert student data into DataFrame
        input_data = pd.DataFrame(

            [student_data],

            columns=features

        )

        print("\nStudent Input:")
        print(input_data)


        # Predict career
        prediction = model.predict(input_data)[0]

        career = str(prediction).strip()


        # Calculate prediction confidence
        confidence = get_prediction_confidence(

            input_data,

            prediction

        )


        # Get career details
        career, details = get_career_details(career)


        # Calculate top three career recommendations
        top_careers = get_top_careers(input_data)


        # Personalized skill gap analysis
        skill_gap_results = analyze_skill_gap(

            student_data,

            career

        )


        # ======================================
        # EXPLAINABLE AI ANALYSIS
        # ======================================

        try:

            career_explanations = explain_prediction(

                model,

                input_data,

                prediction

            )

            print("\nExplainable AI Analysis:")

            for item in career_explanations:

                print(

                    f"{item['skill']}: "

                    f"Sensitivity={item['sensitivity']} "

                    "percentage points"

                )

        except Exception:

            print("ERROR during explainable AI analysis:")

            traceback.print_exc()

            career_explanations = []


        # Print personalized skill gap analysis
        print("\nPersonalized Skill Gap Analysis:")

        for item in skill_gap_results:

            print(

                f"{item['skill']}: "

                f"Current={item['current']}, "

                f"Target={item['target']}, "

                f"Gap={item['gap']}"

            )


        # Print prediction details
        print("\nPredicted Career:", career)

        print("Confidence:", confidence)


        # Print top three career recommendations
        print("\nTop 3 Career Recommendations:")

        for item in top_careers:

            print(

                f"{item['rank']}. "

                f"{item['career']} - "

                f"{item['confidence']:.2f}%"

            )


        # Save prediction only when requested
        history_saved = False

        if request.form.get("save_history") == "yes":

            record_id = save_prediction(

                student_data,

                career,

                confidence,

                top_careers

            )

            history_saved = True

            print("\nPrediction saved successfully!")

            print("Record ID:", record_id)


        # Display the complete result page
        response = app.make_response(

            render_template(

                "result.html",

                career=career,

                details=details,

                confidence=confidence,

                top_careers=top_careers,

                skill_gap_results=skill_gap_results,

                history_saved=history_saved,

                career_explanations=career_explanations

            )

        )


        # Prevent previous results from being cached
        response.headers["Cache-Control"] = (

            "no-cache, no-store, must-revalidate"

        )

        response.headers["Pragma"] = "no-cache"

        response.headers["Expires"] = "0"

        return response


    except Exception:

        print("ERROR during prediction:")

        traceback.print_exc()

        return (

            "Something went wrong during career prediction. "

            "Please check the VS Code terminal."

        ), 500


# ==========================================
# 10. PREDICTION HISTORY PAGE
# ==========================================

@app.route("/history")
def history():

    try:

        records = get_prediction_history()

        response = app.make_response(

            render_template(

                "history.html",

                records=records

            )

        )

        response.headers["Cache-Control"] = "no-store"

        return response

    except Exception:

        print("ERROR loading prediction history:")

        traceback.print_exc()

        return (

            "Unable to load prediction history. "

            "Please check the VS Code terminal."

        ), 500


# ==========================================
# 11. RUN FLASK APPLICATION
# ==========================================

if __name__ == "__main__":

    app.run(

        debug=True,

        use_reloader=False,

        port=5002

    )
