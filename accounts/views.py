from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from .models import Student


def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if Student.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("register")

        if Student.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect("register")

        Student.objects.create(
            username=username,
            email=email,
            password=make_password(password)
        )

        messages.success(request, "Registration Successful")
        return redirect("login")

    return render(request, "register.html")


def login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            student = Student.objects.get(username=username)

            if check_password(password, student.password):
                request.session["student_id"] = student.id
                return redirect("dashboard")

            else:
                messages.error(request, "Invalid Password")

        except Student.DoesNotExist:
            messages.error(request, "Username not found")

    return render(request, "login.html")


def dashboard(request):
    student_id = request.session.get("student_id")

    if not student_id:
        return redirect("login")

    student = Student.objects.get(id=student_id)

    return render(
        request,
        "dashboard.html",
        {"student": student}
    )


def logout(request):
    request.session.flush()
    return redirect("login")
