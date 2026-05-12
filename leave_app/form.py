from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import LeaveApplication


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        if commit:
            user.save()
        return user


class LeaveForm(forms.ModelForm):
    first_name = forms.CharField(max_length=30, required=False, widget=forms.TextInput(attrs={'readonly': 'readonly'}))
    last_name = forms.CharField(max_length=30, required=False, widget=forms.TextInput(attrs={'readonly': 'readonly'}))
    start_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    end_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    year = forms.ChoiceField(choices=LeaveApplication.YEAR_CHOICES, required=False)
    branch = forms.ChoiceField(choices=LeaveApplication.BRANCH_CHOICES, required=False)
    hostel = forms.ChoiceField(choices=LeaveApplication.HOSTEL_CHOICES, required=False)

    class Meta:
        model = LeaveApplication
        fields = ['first_name', 'last_name', 'reason', 'start_date', 'end_date', 'aadhar_number', 'roll_no', 'mobile_number', 'year', 'branch', 'hostel', 'parent_mobile_no']