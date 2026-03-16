class MemoryManager:

    def __init__(self, max_tokens=3000):
        self.messages = []
        self.summary = ""
        self.max_tokens = max_tokens

    def add(self, role, content):
        self.messages.append({"role": role, "content": content})

    def compact(self, llm):
        if len(self.messages) > 10:

            prompt = f"""
Summarize this conversation briefly.

{self.messages}
"""

            summary = llm.generate(prompt)

            self.summary = summary
            self.messages = self.messages[-4:]
