from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
import re
from datetime import datetime, date
from .models import Event
from django.utils import timezone

# Create your views here.
def create_event_view(request):
    if not request.user.is_authenticated:
        return redirect("/login/")
    
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        description = request.POST.get("description", "").strip()
        date = request.POST.get("date")
        time = request.POST.get("time")
        location = request.POST.get("location", "").strip()
        event_type = request.POST.get("event_type")
        contact = request.POST.get("contact", "").strip()
        eventimage = request.FILES.get("eventimage")

    
        if not all([title, description, date, time, location, event_type, contact]):
            messages.error(request, "All fields are required")
            return redirect("create-event")
        
        if len(title) < 5:
            messages.error(request, "Title must contain atleast 5 characters")
            return redirect("create-event") 
        
        phone_regex = r'^[6-9]\d{9}$'

        if not re.match(phone_regex, contact):
            messages.error(request, "Enter a valid phone number")
            return redirect("create-event")
        
        event_date_time = datetime.strptime(f"{date} {time}", "%Y-%m-%d %H:%M")

        if event_date_time < datetime.now():
            messages.error(request, "Event date cannot be in the past")
            return redirect("create-event")
        
        if eventimage:
            if not eventimage.content_type.startswith("image/"):
                messages.error(request, "Only image files are allowed")
                return redirect("create-event")
            

        Event.objects.create(
            title = title,
            description = description,
            date = date,
            time = time,
            location = location,
            event_type = event_type,
            contact = contact,
            eventimage = eventimage,
            created_by = request.user
        )

        messages.success(request, "Event created successfully 🎉")

        if request.user.is_superuser:
            return redirect("/admin-dashboard")
        else:
            return redirect("/dashboard")

    return render(request, "create-event.html")

def edit_event_view(request, id):
    event = get_object_or_404(Event, id=id)
    event_types = Event.EVENT_TYPE

    if request.method == "POST":
        event.title = request.POST.get("title")
        event.description = request.POST.get("description")
        event.date = request.POST.get("date")
        event.time = request.POST.get("time")
        event.location = request.POST.get("location")
        event.event_type = request.POST.get("event_type")
        event.contact = request.POST.get("contact")
        event.eventimage = request.FILES.get("eventimage")

        event.save()
        return redirect("dashboard")
    

    return render(request, "edit-event.html", {"event": event, "event_types": event_types})

def delete_event(request, id):
    print(id)
    if request.method == 'POST':
        event = get_object_or_404(Event, id=id, created_by=request.user)
        print(event)
        event.is_active = False
        event.save()
        messages.success(request, "Event deleted successfully!")
    return redirect("/dashboard/")


def dashboard_view(request):
    events = Event.objects.filter(created_by=request.user,is_active=True)
    for e in events:
        date_today = timezone.now().date()
        if e.date <= date_today:
            e.status = "Complete"
        else:
            e.status = "Upcoming"
    return render(request, "dashboard.html", {"events": events})

def eventDetails_view(request, id):
    event = get_object_or_404(Event, id=id)
    return render(request, 'event-details.html', {"event": event})