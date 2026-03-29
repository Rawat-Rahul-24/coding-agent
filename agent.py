from src.llm import LocalLLM
from src.retrieval import CodeRetriever
from src.memory import MemoryManager
from src.prompt_builder import build_prompt
from src.project_indexer import load_project


MODEL_PATH = "/home/rahul/.cache/llmfit/models/Qwen2.5-3B-Instruct-Q8_0.gguf"


def main():

    llm = LocalLLM(MODEL_PATH)

    project = load_project("./src")

    retriever = CodeRetriever(project)

    memory = MemoryManager()

    while True:

        query = input("\nAsk: ")

        memory.add("user", query)

        code = retriever.search(query)

        print("\nRetrieved code snippets:")
        for i, snippet in enumerate(code, 1):
            print(f"\nSnippet {i}:\n{snippet}")

        prompt = build_prompt(query, code, memory)

        answer = llm.generate(prompt)

        print("\nAgent:", answer)

        memory.add("assistant", answer)

        memory.compact(llm)


if __name__ == "__main__":

    main()
