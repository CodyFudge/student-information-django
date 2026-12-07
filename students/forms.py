from django import forms


class StudentForm(forms.Form):

    MAJOR_CHOICES = [
        ("Computer Science", "Computer Science"),
        ("Software Development", "Software Development"),
        ("Business", "Business"),
        ("Engineering", "Engineering"),
        ("Other", "Other"),
    ]

    CLASS_CHOICES = [
        ("Freshman", "Freshman"),
        ("Sophomore", "Sophomore"),
        ("Junior", "Junior"),
        ("Senior", "Senior"),
    ]

    LANGUAGE_CHOICES = [
        ("Python", "Python"),
        ("C++", "C++"),
        ("Java", "Java"),
        ("JavaScript", "JavaScript"),
        ("C#", "C#"),
    ]

    student_name = forms.CharField(
        label="Student Name",
        max_length=100,
        required=True
    )

    student_id = forms.CharField(
        label="Student ID",
        max_length=30,
        required=True
    )

    major = forms.ChoiceField(
        choices=MAJOR_CHOICES
    )

    class_standing = forms.ChoiceField(
        choices=CLASS_CHOICES,
        widget=forms.RadioSelect
    )

    programming_languages = forms.MultipleChoiceField(
        choices=LANGUAGE_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    graduation_year = forms.IntegerField(
        label="Expected Graduation Year"
    )

    comments = forms.CharField(
        widget=forms.Textarea,
        required=False
    )