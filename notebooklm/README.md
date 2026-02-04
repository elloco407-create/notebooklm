# NotebookLM Slide to Editable PPTX Converter

This tool converts presentation slides (Images or PDFs) into editable PowerPoint (.pptx) files using a Vision Language Model (VLM).

## Features
- Convert PDF slides or Images to PPTX.
- Uses OpenAI GPT-4o (or compatible VLM) to analyze slide layout and content.
- Generates Python code (`python-pptx`) to recreate the slide elements.
- **Mock Mode**: Test the pipeline without API keys using a pre-defined mock response.

## Installation

1.  Clone the repository.
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
    *Note: `pdf2image` requires `poppler` to be installed on your system (e.g., `sudo apt-get install poppler-utils` or `brew install poppler`).*

## Usage

### 1. Set up API Key
Create a `.env` file in the root directory:
```
OPENAI_API_KEY=your_api_key_here
```
Or pass it via the command line `--api_key`.

### 2. Run the Tool
```bash
python main.py input_slide.png output.pptx
```

### 3. Run in Mock Mode (No API Key required)
```bash
python main.py dummy.png output.pptx --mock
```

## Project Structure
- `src/image_utils.py`: PDF conversion and image encoding.
- `src/llm_client.py`: OpenAI API client (and mock logic).
- `src/prompts.py`: System prompt for the VLM.
- `src/ppt_renderer.py`: Executes the generated code to build the PPTX.
- `src/mock_response_script.py`: Contains the mock python code for testing.
- `main.py`: CLI entry point.
