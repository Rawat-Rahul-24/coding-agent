
from llama_cpp import Llama

class LocalLLM:

    def __init__(self, model_path):
        """
        Initializes the LLM class with a specified model path.

        Args:
            model_path (str): The file system path to the pre-trained Llama model to be loaded.

        Attributes:
            llm (Llama): An instance of the Llama model initialized with the provided model path, context size of 4096, and all layers loaded onto the GPU.
        """
        self.llm = Llama(
            model_path=model_path,
            n_ctx=4096,
            n_gpu_layers=28
        )

    def generate(self, prompt):
        response = self.llm.create_chat_completion(
        messages=[
                {"role": "user", "content": prompt}
            ],
            max_tokens=1024,
            temperature=0.2
        )

        choice = response["choices"][0]

        if choice["finish_reason"] == "length":
            print("⚠️ Response truncated")

        return choice["message"]["content"]