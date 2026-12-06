from django import forms
from django.forms.widgets import Input
        
class ContactForm(forms.Form):
    
    student_name = forms.CharField(max_length=100)
    
    student_id = forms.CharField(max_length=20)
    
    major = forms.ChoiceField(choices=[
        ('computer science', 'Computer Science'),
        ('information technology', 'Information Technology'),
        ('software development', 'Software Development'),
    ], widget=forms.Select)
    
    class_standing = forms.ChoiceField(choices=[
        ('freshman', 'Freshman'),
        ('sophomore', 'Sophomore'),
        ('junior', 'Junior'),
        ('senior', 'Senior'),
    ], widget=forms.RadioSelect)
    
    programming_languages = forms.MultipleChoiceField(choices=[
        ('python', 'Python'),
        ('java', 'Java'),
        ('c++', 'C++'),
        ('javascript', 'JavaScript'),
    ], widget=forms.CheckboxSelectMultiple)
    
    grad_year = forms.IntegerField(min_value=2026, max_value=2030)
    
    comments = forms.CharField(widget=forms.Textarea, required=False)
    