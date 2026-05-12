from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.core.mail import send_mail
from django.contrib.auth.models import User
from .form import RegisterForm, LeaveForm
from .models import LeaveApplication


def index(request):
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('admin_dashboard')
        else:
            return redirect('user_dashboard')
    from django.contrib.auth.models import User
    total_students = User.objects.filter(is_staff=False).count()
    total_applications = LeaveApplication.objects.count()
    approved_leaves = LeaveApplication.objects.filter(status='Approved').count()

    # Get testimonials from recent approved leave students
    testimonials = []
    approved_applications = LeaveApplication.objects.filter(status='Approved').select_related('student').order_by('-applied_on')[:4]
    testimonial_texts = [
        "This system made applying for hostel leave so much easier. I used to spend hours in queues, but now it's just a few clicks!",
        "The real-time notifications are amazing. I always know the status of my application without having to visit the office.",
        "The approval process is so fast now. I got my leave approved within minutes!",
        "No more paperwork and long waiting times. This system is a game changer for students."
    ]

    departments = ["Computer Science", "Electrical Engineering", "Mechanical Engineering", "Civil Engineering", "Information Technology"]

    for i, app in enumerate(approved_applications):
        testimonials.append({
            'text': testimonial_texts[i % len(testimonial_texts)],
            'name': app.student.username,
            'department': departments[i % len(departments)],
            'initials': app.student.username[:2].upper()
        })

    # If no approved applications, show default testimonials
    if not testimonials:
        testimonials = [
            {
                'text': "This system made applying for hostel leave so much easier. I used to spend hours in queues, but now it's just a few clicks!",
                'name': "Rahul Sharma",
                'department': "Computer Science",
                'initials': "RS"
            },
            {
                'text': "The real-time notifications are amazing. I always know the status of my application without having to visit the office.",
                'name': "Priya Kumar",
                'department': "Electrical Engineering",
                'initials': "PK"
            }
        ]

    return render(request, 'index.html', {
        'total_students': total_students,
        'total_applications': total_applications,
        'approved_leaves': approved_leaves,
        'testimonials': testimonials,
    })


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Login successful!')
            if user.is_staff:
                return redirect('admin_dashboard')
            else:
                return redirect('user_dashboard')
        else:
            messages.error(request, 'Invalid credentials')
    return render(request, 'login.html')


@login_required
def logout_view(request):
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('home')


@login_required
def apply_leave(request):
    if request.method == 'POST':
        form = LeaveForm(request.POST)
        if form.is_valid():
            leave = form.save(commit=False)
            leave.student = request.user
            leave.first_name = request.user.first_name
            leave.last_name = request.user.last_name
            leave.save()
            # Send email notification to admins
            staff_emails = [user.email for user in User.objects.filter(is_staff=True) if user.email]
            if staff_emails:
                subject = "New Leave Application Submitted"
                message = f"""Dear Admin,

A new leave application has been submitted by {leave.student.username}.

Details:
- Name: {leave.first_name} {leave.last_name}
- Roll No: {leave.roll_no or 'Not provided'}
- Branch: {leave.branch or 'Not provided'}
- Year: {leave.year or 'Not provided'}
- Hostel: {leave.hostel or 'Not provided'}
- Aadhar Number: {leave.aadhar_number or 'Not provided'}
- Mobile Number: {leave.mobile_number or 'Not provided'}
- Parent Mobile No: {leave.parent_mobile_no or 'Not provided'}
- Reason: {leave.reason}
- Start Date: {leave.start_date}
- End Date: {leave.end_date}

Please check the admin dashboard to review and approve/reject the application.

Best regards,
Hostel Leave System"""
                send_mail(subject, message, None, staff_emails)
            messages.success(request, 'Leave applied successfully!')
            return redirect('leave_status')
    else:
        form = LeaveForm(initial={
            'first_name': request.user.first_name,
            'last_name': request.user.last_name,
        })
    return render(request, 'apply_leave.html', {'form': form})


@login_required
def leave_status(request):
    leaves = LeaveApplication.objects.filter(student=request.user).order_by('-applied_on')
    return render(request, 'leave_status.html', {'leaves': leaves})


def is_staff(user):
    return user.is_staff


@login_required
def user_dashboard(request):
    leaves = LeaveApplication.objects.filter(student=request.user).order_by('-applied_on')
    total_leaves = leaves.count()
    approved_leaves = leaves.filter(status='Approved').count()
    pending_leaves = leaves.filter(status='Pending').count()
    rejected_leaves = leaves.filter(status='Rejected').count()
    return render(request, 'user_dashboard.html', {
        'leaves': leaves[:5],  # Show recent 5
        'total_leaves': total_leaves,
        'approved_leaves': approved_leaves,
        'pending_leaves': pending_leaves,
        'rejected_leaves': rejected_leaves,
    })


@login_required
@user_passes_test(is_staff)
def admin_dashboard(request):
    leaves = LeaveApplication.objects.all().order_by('-applied_on')
    total_leaves = leaves.count()
    approved_leaves = leaves.filter(status='Approved').count()
    rejected_leaves = leaves.filter(status='Rejected').count()
    return render(request, 'admin_dashboard.html', {
        'leaves': leaves,
        'total_leaves': total_leaves,
        'approved_leaves': approved_leaves,
        'rejected_leaves': rejected_leaves,
        
    })


@login_required
@user_passes_test(is_staff)
def approve_leave(request, pk):
    leave = get_object_or_404(LeaveApplication, pk=pk)
    leave.status = 'Approved'
    leave.save()
    messages.success(request, f'Leave approved for {leave.student.username}')
    return redirect('admin_dashboard')


@login_required
@user_passes_test(is_staff)
def reject_leave(request, pk):
    leave = get_object_or_404(LeaveApplication, pk=pk)
    leave.status = 'Rejected'
    leave.save()
    messages.success(request, f'Leave rejected for {leave.student.username}')
    return redirect('admin_dashboard')