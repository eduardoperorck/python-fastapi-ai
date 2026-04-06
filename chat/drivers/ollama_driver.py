import json

import httpx


class OllamaDriver:
    def __init__(self, base_url: str = "http://localhost:11434", model: str = "phi3:mini"):
        self.base_url = base_url
        self.model = model
        self.endpoint = f"{self.base_url}/api/generate"

    def send_prompt(self, prompt: str) -> str:
        payload = {"model": self.model, "prompt": prompt, "stream": False}

        try:
            response = httpx.post(self.endpoint, json=payload, timeout=120.0)
            response.raise_for_status()
            result = response.json()
            return result.get("response", "Error retrieving response")
        except httpx.HTTPError as e:
            return f"Error communicating with Ollama: {str(e)}"
        except json.JSONDecodeError:
            return "Error processing LLM response"

