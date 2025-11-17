from django.shortcuts import render
from django.core.files.storage import default_storage
from .ocr_api import extract_text_from_image, generate_notes_with_ai
import os


def home(request):
    """Home page with preview of latest question papers."""
    from PYQs.models import QuestionPaper
    
    preview_papers = QuestionPaper.objects.all()[:6]
    
    # Extract text from each paper (optional - for display)
    for paper in preview_papers:
        if paper.image:
            try:
                paper.extracted_text = extract_text_from_image(paper.image.path)[:500]  # first 500 chars
                paper.ai_notes = generate_notes_with_ai(paper.extracted_text)[:500]  # first 500 chars
            except Exception:
                paper.extracted_text = ""
                paper.ai_notes = ""
        else:
            paper.extracted_text = ""
            paper.ai_notes = ""
    
    return render(request, 'home.html', {'preview_papers': preview_papers})


def upload_and_process(request):
    """Upload image, extract text, and generate notes."""
    extracted_text = ""
    ai_notes = ""
    error_message = ""
    
    if request.method == 'POST' and request.FILES.get('image'):
        try:
            uploaded_file = request.FILES['image']
            
            # Save uploaded file temporarily
            file_path = default_storage.save(f'temp/{uploaded_file.name}', uploaded_file)
            full_path = default_storage.path(file_path)
            
            # Extract text from uploaded image
            extracted_text = extract_text_from_image(full_path)
            
            # Generate AI notes
            if extracted_text and not extracted_text.startswith("Error"):
                ai_notes = generate_notes_with_ai(extracted_text)
            else:
                error_message = extracted_text
                extracted_text = ""
            
            # Clean up temp file
            if os.path.exists(full_path):
                os.remove(full_path)
                
        except Exception as e:
            error_message = f"Error processing image: {str(e)}"
    
    context = {
        'extracted_text': extracted_text,
        'ai_notes': ai_notes,
        'error_message': error_message,
    }
    
    return render(request, 'upload_and_process.html', context)
