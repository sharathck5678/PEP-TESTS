from django.http import HttpResponse

def student_dashboard(request):
    return HttpResponse("Student Dashboard – LMS")
