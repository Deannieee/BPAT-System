from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model
from .models import Employee
from django.contrib.auth.hashers import check_password

class EmployeeBackend(ModelBackend):
    def authenticate(self, request, email=None, password=None, **kwargs):
        # 1. Try to authenticate as an Employee for your App
        try:
            # Look up emp by the email field defined in models
            employee = Employee.objects.get(email=email)
            # Verify the hashed pw
            if check_password(password, employee.password):
                return employee
        except Employee.DoesNotExist:
            pass

        # 2. Try default Django user (for Admin access)
        UserModel = get_user_model()
        try:
            user = UserModel.objects.get(email=email)
            if user.check_password(password):
                return user
        except UserModel.DoesNotExist:
            return None
        
    def get_user(self, user_id):
        # Check Employee table first
        try:
            return Employee.objects.get(pk=user_id)
        except Employee.DoesNotExist:
            # Check default User table
            UserModel = get_user_model()
            try:
                return UserModel.objects.get(pk=user_id)
            except UserModel.DoesNotExist:
                return None