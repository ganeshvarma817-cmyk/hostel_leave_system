from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class LeaveApplication(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    YEAR_CHOICES = [
        ('1', '1'),
        ('2', '2'),
        ('3', '3'),
        ('4', '4'),
    ]

    BRANCH_CHOICES = [
        ('CS', 'CS'),
        ('IT', 'IT'),
        ('AI', 'AI'),
        ('AG', 'AG'),
        ('EX', 'EX'),
        ('DS', 'DS'),
        ('EC', 'EC'),
    ]

    HOSTEL_CHOICES = [
        ('Satpura', 'Satpura'),
        ('Vindhyachal', 'Vindhyachal'),
        ('Narmada', 'Narmada'),
    ]

    student = models.ForeignKey(User, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=30, blank=True, null=True)
    last_name = models.CharField(max_length=30, blank=True, null=True)
    reason = models.TextField()
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    applied_on = models.DateTimeField(auto_now_add=True)
    aadhar_number = models.CharField(max_length=12, blank=True, null=True)
    roll_no = models.CharField(max_length=20, blank=True, null=True)
    mobile_number = models.CharField(max_length=10, blank=True, null=True)
    year = models.CharField(max_length=10, choices=YEAR_CHOICES, blank=True, null=True)
    branch = models.CharField(max_length=10, choices=BRANCH_CHOICES, blank=True, null=True)
    hostel = models.CharField(max_length=20, choices=HOSTEL_CHOICES, blank=True, null=True)
    parent_mobile_no = models.CharField(max_length=10, blank=True, null=True)

    def __str__(self):
        return f"{self.student.username} ({self.start_date} to {self.end_date}) - {self.status}"