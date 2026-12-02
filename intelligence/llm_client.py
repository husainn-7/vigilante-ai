import json
import urllib.request
import urllib.error


class LocalLLM:

    def __init__(
        self,
        model="llama3.2:1b",
        host="http://localhost:11434"
    ):

        self.model = model
        self.host = host

    def generate(self, prompt):

        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.2,
                "num_ctx": 4096,
                "num_predict": 700
            }
        }

        request = urllib.request.Request(
            f"{self.host}/api/generate",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json"
            },
            method="POST"
        )

        try:

            with urllib.request.urlopen(
                request,
                timeout=180
            ) as response:

                result = json.loads(
                    response.read().decode("utf-8")
                )

                return result["response"]

        except (
            urllib.error.URLError,
            TimeoutError
        ) as error:

            raise RuntimeError(
                f"Ollama connection failed: {error}"
            ) from error