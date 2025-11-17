import os
import pytesseract
from PIL import Image
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# set path to tesseract executable
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Configure Google API
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if GOOGLE_API_KEY:
    genai.configure(api_key=GOOGLE_API_KEY)

def extract_text_from_image(image_path: str) -> str:
    """Extract text from image using Tesseract OCR."""
    try:
        img = Image.open(image_path)
        text = pytesseract.image_to_string(img, lang='eng')
        return text
    except FileNotFoundError:
        return "Image not found"
    except Exception as e:
        return f"Error extracting text: {str(e)}"

def generate_notes_with_ai(text: str) -> str:
    """Send extracted text to Gemini AI and get generated notes."""
    if not text:
        return "No text provided"
    
    if not GOOGLE_API_KEY:
        return "Google API key not configured"
    
    try:
        model = genai.GenerativeModel("models/gemini-2.5-flash")
        prompt = f"Generate detailed study notes from this text pointwise and direct to point:\n\n{text}"
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating notes: {str(e)}"