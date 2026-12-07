from django.shortcuts import render
from .forms import StudentForm

def student_registration(request):

    if request.method == "POST":
        form = StudentForm(request.POST)

        if form.is_valid():
            student = form.cleaned_data

            return render(
                request,
                "students/results.html",
                {"student": student}
            )

    else:
        form = StudentForm()

    return render(
        request,
        "students/registration.html",
        {"form": form}
    )