import requests
import json

class OllamaDriver:
    """
    Driver responsible for communication with the LLM hosted on Ollama
    using the Requests library
    """

    def __init__(self, base_url="http://localhost:11434", model="phi3:mini"):
        """
        Initializes the driver with the Ollama URL and default model
        """
        self.base_url = base_url
        self.model = model
        self.endpoint = f"{self.base_url}/api/generate"

    def send_prompt(self, prompt):
        """
        Sends the prompt to the LLM and returns the response
        """
        # Request payload
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        try:
            # POST request using Requests library
            response = requests.post(
                self.endpoint,
                json=payload,
                headers={"Content-Type": "application/json"}
            )

            # Verify request success
            response.raise_for_status()

            # Extract LLM response
            result = response.json()
            return result.get('response', 'Error retrieving response')

        except requests.exceptions.RequestException as e:
            # Connection error handling
            return f"Error communicating with Ollama: {str(e)}"
        except json.JSONDecodeError:
            # Parsing error handling
            return "Error processing LLM response"