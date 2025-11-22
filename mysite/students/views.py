from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Q
from .models import Student
from .forms import StudentForm


# Function-based view for homepage
def home(request):
    return render(request, 'students/home.html')


class StudentListView(ListView):
    model = Student
    template_name = "students/student_list.html"
    context_object_name = "students"
    paginate_by = 5  # 5 students per page

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q')
        
        # DEBUG MESSAGES
        print("=== DEBUG: Search query =", search_query)
        
        if search_query:
            # Only search by fields that actually exist in your model
            queryset = queryset.filter(
                Q(name__icontains=search_query) |
                Q(course__icontains=search_query) |
                Q(year_level__icontains=search_query)
            )
            print(f"=== DEBUG: Found {queryset.count()} results for '{search_query}'")
        
        return queryset


class StudentCreateView(CreateView):
    model = Student
    form_class = StudentForm
    template_name = "students/student_form.html"
    success_url = reverse_lazy("students:list")


class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    template_name = "students/student_form.html"
    success_url = reverse_lazy("students:list")


class StudentDeleteView(DeleteView):
    model = Student
    template_name = "students/student_confirm_delete.html"
    success_url = reverse_lazy("students:list")


# Additional view for Student Information System homepage
def student_information_system(request):
    return render(request, 'students/student_information_system.html')


# View for handling search functionality (alternative to class-based search)
def search_students(request):
    query = request.GET.get('q', '')
    students = Student.objects.all()
    
    if query:
        # Use only existing fields
        students = students.filter(
            Q(name__icontains=query) |
            Q(course__icontains=query) |
            Q(year_level__icontains=query)
        )
    
    context = {
        'students': students,
        'query': query
    }
    return render(request, 'students/student_list.html', context)


# Error handlers
def custom_404(request, exception):
    return render(request, '404.html', status=404)


def custom_500(request):
    return render(request, '500.html', status=500)