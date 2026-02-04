import os
from openai import OpenAI
from .prompts import SYSTEM_PROMPT
from .image_utils import encode_image_to_base64

def get_slide_code(image_path: str, api_key: str = None, mock: bool = False) -> str:
    """
    Sends the slide image to the VLM (or returns a mock response) and returns the generated Python code.
    """
    if mock:
        print("Using Mock Mode...")
        # Lazy import to avoid circular dependencies or missing file errors during initial setup
        try:
            from .mock_response_script import MOCK_SCRIPT_CONTENT
            return MOCK_SCRIPT_CONTENT
        except ImportError:
            # Fallback if the mock script isn't properly set up as a module variable
            # Try reading the file directly
            try:
                with open(os.path.join(os.path.dirname(__file__), 'mock_response_script.py'), 'r') as f:
                    return f.read()
            except FileNotFoundError:
                 return "print('Mock script not found.')"

    if not api_key:
        raise ValueError("API Key is required for non-mock execution.")

    client = OpenAI(api_key=api_key)

    base64_image = encode_image_to_base64(image_path)

    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text", 
                            "text": "Recreate this slide as a python-pptx script."
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{base64_image}"
                            }
                        }
                    ]
                }
            ],
            max_tokens=4096
        )
        return response.choices[0].message.content
    except Exception as e:
        raise RuntimeError(f"VLM API call failed: {e}")
