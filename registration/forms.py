from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'age', 'email', 'grade']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Enter your name'}),
            'age': forms.NumberInput(attrs={'placeholder': 'Enter your age'}),
            'email': forms.EmailInput(attrs={'placeholder': 'example@gmail.com'}),
            'grade': forms.TextInput(attrs={'placeholder': 'Enter your grade'})
        }

# Name check
def clean_name(self):
    name = self.cleaned_data.get('name')
    if len(name) < 3:
        raise forms.ValidationError("Name should be greater than 3 characters.")
    return name

# Age check
def clean_age(self):
    age = self.cleaned_data.get('age')

    if age < 6 or age > 18:
        raise forms.ValidationError("Age must be between 6 to 18")
    return age