import unittest

import pandas as pd

from app import (
    app,
    model,
    features,
    BASE_DIR,
    get_top_careers
)


class PublicDemoTests(unittest.TestCase):

    def setUp(self):

        app.config["TESTING"] = True

        self.client = app.test_client()

        self.valid_data = {

            "programming": 5,

            "mathematics": 4,

            "communication": 3,

            "creativity": 2,

            "analytical_thinking": 5,

            "business_interest": 2,

            "design_interest": 1

        }


    def test_home_page(self):

        response = self.client.get("/")

        self.assertEqual(
            response.status_code,
            200
        )

        html = response.get_data(as_text=True)

        self.assertIn("CareerPath", html)

        self.assertIn("Public Demo", html)

        self.assertNotIn('name="save_history"', html)

        self.assertNotIn('href="/history"', html)


    def test_health_check(self):

        response = self.client.get("/health")

        self.assertEqual(
            response.status_code,
            200
        )

        self.assertEqual(
            response.get_json()["status"],
            "healthy"
        )

        self.assertEqual(
            response.get_json()["mode"],
            "public_demo"
        )


    def test_career_prediction(self):

        response = self.client.post(
            "/predict",
            data=self.valid_data
        )

        self.assertEqual(
            response.status_code,
            200
        )

        html = response.get_data(as_text=True)

        self.assertIn(
            "Recommended Career:",
            html
        )

        self.assertTrue(
            any(
                str(career) in html
                for career in model.classes_
            )
        )


    def test_missing_input(self):

        data = self.valid_data.copy()

        del data["programming"]

        response = self.client.post(
            "/predict",
            data=data
        )

        self.assertEqual(
            response.status_code,
            400
        )


    def test_invalid_rating(self):

        data = self.valid_data.copy()

        data["programming"] = 8

        response = self.client.post(
            "/predict",
            data=data
        )

        self.assertEqual(
            response.status_code,
            400
        )


    def test_invalid_text_input(self):

        data = self.valid_data.copy()

        data["programming"] = "invalid"

        response = self.client.post(
            "/predict",
            data=data
        )

        self.assertEqual(
            response.status_code,
            400
        )


    def test_top_three_careers(self):

        input_data = pd.DataFrame(
            [self.valid_data],
            columns=features
        )

        top_careers = get_top_careers(
            input_data
        )

        self.assertEqual(
            len(top_careers),
            3
        )

        probabilities = [
            item["confidence"]
            for item in top_careers
        ]

        self.assertEqual(
            probabilities,
            sorted(probabilities, reverse=True)
        )

        response = self.client.post(
            "/predict",
            data=self.valid_data
        )

        self.assertIn(
            "Top 3 Career Recommendations",
            response.get_data(as_text=True)
        )


    def test_explainable_ai_and_skill_gap(self):

        response = self.client.post(
            "/predict",
            data=self.valid_data
        )

        self.assertEqual(
            response.status_code,
            200
        )

        html = response.get_data(as_text=True)

        self.assertIn("Explainable AI", html)

        self.assertIn("Skill Gap", html)


    def test_pdf_button(self):

        response = self.client.post(
            "/predict",
            data=self.valid_data
        )

        self.assertIn(
            "Print / Save as PDF",
            response.get_data(as_text=True)
        )


    def test_history_disabled(self):

        response = self.client.get(
            "/history"
        )

        self.assertEqual(
            response.status_code,
            403
        )

        self.assertIn(
            "Prediction History Disabled",
            response.get_data(as_text=True)
        )


    def test_forced_save_is_ignored(self):

        database_path = (
            BASE_DIR / "database" / "career_history.db"
        )

        before = (
            database_path.read_bytes()
            if database_path.exists()
            else None
        )

        data = self.valid_data.copy()

        data["save_history"] = "yes"

        response = self.client.post(
            "/predict",
            data=data
        )

        self.assertEqual(
            response.status_code,
            200
        )

        after = (
            database_path.read_bytes()
            if database_path.exists()
            else None
        )

        self.assertEqual(
            before,
            after
        )

        html = response.get_data(as_text=True)

        self.assertNotIn(
            "saved successfully",
            html
        )

        self.assertNotIn(
            'href="/history"',
            html
        )


    def test_no_cache_headers(self):

        response = self.client.post(
            "/predict",
            data=self.valid_data
        )

        self.assertEqual(
            response.status_code,
            200
        )

        self.assertIn(
            "no-store",
            response.headers.get(
                "Cache-Control",
                ""
            )
        )


if __name__ == "__main__":

    unittest.main(
        verbosity=2
    )
    