import os
from dotenv import load_dotenv
from google import genai

load_dotenv()


class LLMInitializer:

    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")

        if not self.api_key:
            raise ValueError("GEMINI_API_KEY is not set")

        self.client = genai.Client(api_key=self.api_key)

    def initialize_llm(self):
        
        class GeminiLLM:
            def __init__(self, client):
                self.client = client
            def invoke(self, prompt):
                response = self.client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                    )
                return response.text
        return GeminiLLM(self.client)

    def initialize_embeddings(self):
        from langchain_huggingface import HuggingFaceEmbeddings

        return HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-mpnet-base-v2"
        )
