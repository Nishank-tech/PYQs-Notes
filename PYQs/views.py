from django.shortcuts import render, get_object_or_404
from .models import QuestionPaper

def PYQsHome(request):
    """Display all question papers with filter/search options."""
    papers = QuestionPaper.objects.all()
    
    # Filter by year
    year = request.GET.get('year')
    if year:
        papers = papers.filter(year=year)
    
    # Filter by course name
    course_name = request.GET.get('course_name')
    if course_name:
        papers = papers.filter(course_name__icontains=course_name)
    
    # Filter by course code
    course_code = request.GET.get('course_code')
    if course_code:
        papers = papers.filter(course_code__icontains=course_code)
    
    # Get unique years for filter dropdown
    all_years = QuestionPaper.objects.values_list('year', flat=True).distinct().order_by('-year')
    
    # Get unique course names for filter dropdown
    all_courses = QuestionPaper.objects.values_list('course_name', flat=True).distinct().order_by('course_name')
    
    context = {
        'papers': papers,
        'all_years': all_years,
        'all_courses': all_courses,
        'selected_year': year,
        'selected_course': course_name,
        'selected_course_code': course_code,
    }
    
    return render(request, 'PYQs/PYQsHome.html', context)

def question_paper_detail(request, pk):
    """Display a single question paper."""
    paper = get_object_or_404(QuestionPaper, pk=pk)
    return render(request, 'PYQs/question_paper_detail.html', {'paper': paper})
