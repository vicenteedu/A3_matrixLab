"""Application integration tests. Run with unittest discovery."""
import unittest
from matrixlab import create_app


class ApplicationTests(unittest.TestCase):
    def setUp(self):
        self.client = create_app({"TESTING": True}).test_client()

    def test_home_and_local_assets(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn('lang="pt-BR"', response.get_data(as_text=True))
        for filename in ("css/app.css", "js/app.js", "js/icons.js", "js/matrix-editor.js", "favicon.svg"):
            with self.subTest(asset=filename):
                with self.client.get(f"/static/{filename}") as asset:
                    self.assertEqual(asset.status_code, 200)

    def test_health_contract(self):
        response = self.client.get("/api/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"application": "MatrixLab", "phase": 1, "status": "ok"})

    def test_removed_module_is_unavailable(self):
        self.assertEqual(self.client.get("/api/graph/example").status_code, 404)
        self.assertNotIn("#graphs", self.client.get("/").get_data(as_text=True))
        with self.client.get("/static/js/graph-view.js") as asset:
            self.assertEqual(asset.status_code, 404)

    def test_missing_api_returns_json_error(self):
        response = self.client.get("/api/missing")
        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json["error"]["code"], "not_found")

    def test_missing_page_has_return_link(self):
        response = self.client.get("/missing")
        self.assertEqual(response.status_code, 404)
        self.assertIn('href="/"', response.get_data(as_text=True))


if __name__ == "__main__":
    unittest.main()
