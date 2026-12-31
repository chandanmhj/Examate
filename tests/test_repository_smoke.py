from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class RepositorySmoke(unittest.TestCase):
    def test_entrypoint(self):
        import ast

        path = ROOT / "exam-platform-test/main-backend/app.py"
        source = path.read_text(encoding="utf-8-sig")
        tree = ast.parse(source)
        compile(tree, str(path), "exec")
        names = {getattr(item, "name", None) for item in tree.body}
        names.update(item.id for item in ast.walk(tree) if isinstance(item, ast.Name) and isinstance(item.ctx, ast.Store))
        self.assertIn("app", names)

    def test_python_sources_compile(self):
        for relative in (
            'exam-platform-test/main-backend/app.py',
            'exam-platform-test/main-backend/dashboard.py',
            'exam-platform-test/test-attendee/app.py',
        ):
            with self.subTest(path=relative):
                compile((ROOT / relative).read_bytes(), relative, "exec")


if __name__ == "__main__":
    unittest.main()
