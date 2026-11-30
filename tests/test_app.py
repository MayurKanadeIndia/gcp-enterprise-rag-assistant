import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from app import cosine_similarity, generate_answer, load_documents, retrieve


class RagTests(unittest.TestCase):
    def test_identical_vectors(self):
        self.assertAlmostEqual(cosine_similarity([1, 2], [1, 2]), 1.0)

    def test_orthogonal_vectors(self):
        self.assertAlmostEqual(cosine_similarity([1, 0], [0, 1]), 0.0)

    def test_load_documents(self):
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, "example.txt").write_text("Test policy", encoding="utf-8")
            Path(directory, "empty.txt").write_text("", encoding="utf-8")
            self.assertEqual(load_documents(directory), [("example.txt", "Test policy")])

    @patch("app.embed_texts", return_value=[[1, 0], [0, 1], [1, 0]])
    def test_retrieval_ranking(self, mock_embed):
        docs = [("deploy.txt", "Deploy"), ("access.txt", "Access")]
        ranked = retrieve("Deployment", docs, top_k=1)
        self.assertEqual(ranked[0][1], "deploy.txt")
        mock_embed.assert_called_once_with(["Deploy", "Access", "Deployment"])

    @patch("app.post_json", return_value={"response": "Two approvals."})
    def test_generation_receives_context(self, mock_post):
        answer = generate_answer("How many approvals?", [(1.0, "policy.txt", "Two approvals required.")])
        self.assertEqual(answer, "Two approvals.")
        endpoint, payload = mock_post.call_args.args
        self.assertEqual(endpoint, "/api/generate")
        self.assertIn("Two approvals required.", payload["prompt"])
        self.assertFalse(payload["stream"])

    def test_blank_question(self):
        with self.assertRaises(ValueError):
            retrieve(" ", [("test.txt", "Text")])
