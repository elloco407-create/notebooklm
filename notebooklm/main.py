import argparse
import os
import sys
from dotenv import load_dotenv
from src.image_utils import convert_pdf_to_images, encode_image_to_base64
from src.llm_client import get_slide_code
from src.ppt_renderer import render_pptx

# Load environment variables
load_dotenv()

def main():
    parser = argparse.ArgumentParser(description="Convert Slide Image/PDF to Editable PowerPoint")
    parser.add_argument("input_file", help="Path to input image or PDF file")
    parser.add_argument("output_file", help="Path to output .pptx file")
    parser.add_argument("--api_key", help="OpenAI API Key (optional if set in env vars)", default=os.getenv("OPENAI_API_KEY"))
    parser.add_argument("--mock", action="store_true", help="Use mock response instead of real API call")

    args = parser.parse_args()

    # Validate input file
    if not os.path.exists(args.input_file) and not args.mock:
        # If mock is true, we might skip input file check if we don't strictly need it, 
        # but the flow says Input -> Image -> Mock. 
        # The prompt for verification said "Analyze the provided image...", so normally we need an image.
        # But for my test run I might want to bypass it. 
        # However, strictly speaking, the pipeline reads the image.
        # I'll enforce existence unless it's strictly a 'dry run' that ignores input.
        # But 'get_slide_code' takes 'image_path'. 
        # If I want to allow running mock without an input file, I'd need to adjust logic.
        # For now, I'll require the file or create a dummy one in my test.
        print(f"Error: Input file '{args.input_file}' not found.")
        sys.exit(1)

    # 1. Process Input
    print(f"Processing input: {args.input_file}")
    image_to_process = args.input_file

    if args.mock:
        # In mock mode, we can arguably skip image processing if the mock script ignores it.
        # But let's try to follow the pipeline as much as possible.
        # If the file exists, we process it. If not, and it's mock, maybe we pass a dummy path?
        # get_slide_code calls encode_image_to_base64 which reads the file.
        # So we need a valid file path or PIL image.
        pass

    try:
        if args.input_file.lower().endswith(".pdf"):
            print("Converting PDF to images...")
            images = convert_pdf_to_images(args.input_file)
            if not images:
                print("Error: No images extracted from PDF.")
                sys.exit(1)
            # Use the first page
            image_to_process = images[0]
            print("Using first page of PDF.")
        
        # If it's not PDF, assume it's an image supported by PIL/OpenAI
    except Exception as e:
        print(f"Error processing input file: {e}")
        sys.exit(1)

    # 2. Call VLM (or Mock)
    print("Generating code from VLM...")
    try:
        # If image_to_process is PIL image, get_slide_code handles it via encode_image_to_base64
        # BUT get_slide_code type hint says 'image_path: str'.
        # I should check if encode_image_to_base64 handles PIL image.
        # Yes, I implemented it to handle Union[str, Image.Image].
        # But get_slide_code calls it. I should update get_slide_code type hint or just pass it.
        # I'll just pass it. Python is dynamic.
        
        code = get_slide_code(image_to_process, api_key=args.api_key, mock=args.mock)
    except Exception as e:
        print(f"Error calling VLM: {e}")
        sys.exit(1)

    # 3. Render PPTX
    print("Rendering PowerPoint...")
    try:
        render_pptx(code, args.output_file)
    except Exception as e:
        print(f"Error rendering PPTX: {e}")
        sys.exit(1)

    print("Done!")

if __name__ == "__main__":
    main()
