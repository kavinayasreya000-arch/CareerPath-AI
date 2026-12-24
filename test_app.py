
import unittest
import tempfile

from pathlib import Path
from unittest.mock import patch

from app import app

import database_manager


# ==========================================
# AUTOMATED APPLICATION TESTS
# ==========================================

class CareerAppTests(unittest.TestCase):

    def setUp(self):

        app.config["TESTING"] = True

        self.client = app.test_client()

        # Use a temporary database for testing
        # without modifying actual saved assessments.

        self.temp_dir = tempfile.TemporaryDirectory()

        self.addCleanup(self.temp_dir.cleanup)

        test_database = (

            Path(self.temp_dir.name) / "test_history.db"

        )

        self.database_patch = patch.object(

            database_manager,

            "DATABASE_PATH",

            test_database

        )

        self.database_patch.start()

        self.addCleanup(self.database_patch.stop)


        # Sample student profile
        self.student_data = {

            "programming": 4,

            "mathematics": 5,

            "communication": 3,

            "creativity": 2,

            "analytical_thinking": 5,

            "business_interest": 2,

            "design_interest": 1

        }


    # ======================================
    # TEST 1 - HOME PAGE
    # ======================================

    def test_home_page(self):

        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"CareerPath",
            response.data
        )


    # ======================================
    # TEST 2 - CAREER PREDICTION
    # ======================================

    def test_career_prediction(self):

        response = self.client.post(

            "/predict",

            data=self.student_data

        )

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"Recommended Career",
            response.data
        )


    # ======================================
    # TEST 3 - MISSING INPUT
    # ======================================

    def test_missing_input(self):

        invalid_data = self.student_data.copy()

        del invalid_data["programming"]

        response = self.client.post(

            "/predict",

            data=invalid_data

        )

        self.assertEqual(response.status_code, 400)


    # ======================================
    # TEST 4 - INVALID RATING RANGE
    # ======================================

    def test_invalid_rating(self):

        invalid_data = self.student_data.copy()

        invalid_data["programming"] = 10

        response = self.client.post(

            "/predict",

            data=invalid_data

        )

        self.assertEqual(response.status_code, 400)


    # ======================================
    # TEST 5 - INVALID TEXT INPUT
    # ======================================

    def test_invalid_text_input(self):

        invalid_data = self.student_data.copy()

        invalid_data["programming"] = "invalid"

        response = self.client.post(

            "/predict",

            data=invalid_data

        )

        self.assertEqual(response.status_code, 400)


    # ======================================
    # TEST 6 - TOP THREE CAREERS
    # ======================================

    def test_top_three_careers(self):

        response = self.client.post(

            "/predict",

            data=self.student_data

        )

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"Top 3 Career Recommendations",
            response.data
        )


    # ======================================
    # TEST 7 - SKILL GAP ANALYSIS
    # ======================================

    def test_skill_gap_analysis(self):

        response = self.client.post(

            "/predict",

            data=self.student_data

        )

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"Personalized Skill Gap Analysis",
            response.data
        )


    # ======================================
    # TEST 8 - EXPLAINABLE AI
    # ======================================

    def test_explainable_ai(self):

        response = self.client.post(

            "/predict",

            data=self.student_data

        )

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"Top 3 Most Sensitive Input Features",
            response.data
        )


    # ======================================
    # TEST 9 - HISTORY PAGE
    # ======================================

    def test_history_page(self):

        response = self.client.get("/history")

        self.assertEqual(response.status_code, 200)


    # ======================================
    # TEST 10 - SAVE PREDICTION
    # ======================================

    def test_save_prediction(self):

        data = self.student_data.copy()

        data["save_history"] = "yes"

        response = self.client.post(

            "/predict",

            data=data

        )

        self.assertEqual(response.status_code, 200)

        records = database_manager.get_prediction_history()

        self.assertEqual(len(records), 1)

        self.assertEqual(

            records[0]["student_ratings"],

            self.student_data

        )

        self.assertEqual(

            len(records[0]["top_careers"]),

            3

        )


    # ======================================
    # TEST 11 - OPTIONAL SAVING
    # ======================================

    def test_prediction_without_saving(self):

        response = self.client.post(

            "/predict",

            data=self.student_data

        )

        self.assertEqual(response.status_code, 200)

        records = database_manager.get_prediction_history()

        self.assertEqual(len(records), 0)


    # ======================================
    # TEST 12 - PDF EXPORT BUTTON
    # ======================================

    def test_pdf_button(self):

        response = self.client.post(

            "/predict",

            data=self.student_data

        )

        self.assertEqual(response.status_code, 200)

        self.assertIn(
            b"window.print()",
            response.data
        )


# ==========================================
# RUN AUTOMATED TESTS
# ==========================================

if __name__ == "__main__":

    unittest.main(verbosity=2)
