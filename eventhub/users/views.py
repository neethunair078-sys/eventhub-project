from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
import re
from events.models import Event
def register_view(request):
    if request.method == "POST":
        name = request.POST.get("fullname", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "").strip()

        # Name validation

        if not name or len(name) < 2:
            messages.error(request, "Name must contain atleast 2 characters")
            return redirect("register")
        
        # Email validation

        email_regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if not re.match(email_regex, email):
            messages.error(request, "Enter a valid email")
            return redirect("register")
        if User.objects.filter(username=email).exists():
            messages.error(request, "Email already registered")
            return redirect("register")
        
        # Password validation

        password_regex = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%?&#])[A-Za-z\d@$!%?&#]{8,}$'

        if not re.match(password_regex, password):
            messages.error(request, "Password must contain min 8 characters, lowercase, uppercase, numbers & symbols")
            return redirect("register")

    
        User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=name
        )

        messages.success(request, "Account created successfully! Please login")
        return redirect("login")

    
    return render(request, "register.html")

def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email").strip()
        password = request.POST.get("password")

        # Email validation
        email_regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'

        if not re.match(email_regex, email):
            messages.error(request, "Enter a valid email")
            return redirect("login")
        
        # Password validation

        if not password:
            messages.error(request, "Password cannot be empty")

        # Authentication

        try:
            user_obj = User.objects.get(email=email)
            user = authenticate(username = user_obj.username, password=password)
        except User.DoesNotExist:
                user = None
            
        if user:
            login(request, user)
            messages.success(request, "Login successful! Welcome back 🎉")
            print("success")
            return redirect("homepage")
        else:
            messages.error(request, "Invalid email or password")
            return redirect("login")
        
        
    return render(request, "login.html")

def home_view(request):
    event_type = request.GET.get("type")
    events = Event.objects.filter(is_active = True)

    if event_type:
        events = events.filter(event_type=event_type)

    events = events.order_by("date")

    return render(request, "index.html", {"selected_type": event_type, "events": events})


def admin_dashboard_view(request):
    user = request.user
    return render(request, "admin-dashboard.html", {"user": user})