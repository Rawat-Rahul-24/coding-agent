import os


def load_project(path):

    files = {}

    for root, _, filenames in os.walk(path):

        for f in filenames:

            if f.endswith(".py"):
                print("Indexing:", f)
                full = os.path.join(root, f)

                with open(full) as file:

                    files[full] = file.read()

    return files
