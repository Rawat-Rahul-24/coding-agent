import os


def load_project(project_path):

    IGNORE_DIRS = {".git", "__pycache__", "venv", ".venv", "node_modules"}
    ALLOWED_EXTENSIONS = {".py", ".md", ".js", ".ts"}

    texts = {}

    for root, dirs, files in os.walk(project_path):

        dirs[:] = [
            d for d in dirs
            if d not in IGNORE_DIRS and not d.startswith(".")
        ]
        for file in files:

            if not any(file.endswith(ext) for ext in ALLOWED_EXTENSIONS):
                continue

            path = os.path.join(root, file)

            with open(path, "r", encoding="utf-8") as f:
                texts[path] = f.read()

    return texts
