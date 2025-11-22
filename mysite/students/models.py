# students/models.py
from django.db import models

class Student(models.Model):
    COURSE_CHOICES = [
        ('BSIT', 'Bachelor of Science in Information Technology'),
        ('BSCS', 'Bachelor of Science in Computer Science'),
        ('BSIS', 'Bachelor of Science in Information Systems'),
    ]
    
    YEAR_LEVEL_CHOICES = [
        ('1', '1st Year'),
        ('2', '2nd Year'),
        ('3', '3rd Year'),
        ('4', '4th Year'),
    ]
    
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.CharField(max_length=10, choices=COURSE_CHOICES)
    year_level = models.CharField(max_length=1, choices=YEAR_LEVEL_CHOICES)
    
    def __str__(self):
        return self.name
    
    def get_course_display(self):
        return dict(self.COURSE_CHOICES).get(self.course, self.course)
    
    def get_year_level_display(self):
        return dict(self.YEAR_LEVEL_CHOICES).get(self.year_level, self.year_level)