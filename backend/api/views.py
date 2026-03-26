from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes
from rest_framework.views import APIView
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from django.contrib.auth.hashers import check_password
from .models import Employee, Department, Position, PasswordResetOTP, Position, UserRole

import email, random
from django.utils import timezone
from datetime import timedelta
from django.core.mail import send_mail
from django.conf import settings

# Create your views here.

class EmployeeLoginView(APIView):
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        intended_role = request.data.get('role') # From Pat

        if not email or not password:
            return Response(
                {"error": "Email and password required"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            employee = Employee.objects.get(email=email, isArchived=False)
        except Employee.DoesNotExist:
            return Response(
                {"error": "Invalid credentials"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        if not check_password(password, employee.password):
            return Response(
                {"error": "Invalid credentials"},
                status=status.HTTP_401_UNAUTHORIZED
            )
        
        if not employee.isVerified:
            return Response(
                {"error": "Your account is pending admin verification. Please wait for confirmation."},
                status=status.HTTP_403_FORBIDDEN
            )
        
        user_role = employee.role.role_name if employee.role else "User"

        if user_role != "User":
            return Response(
                {"error": "Access denied. Only Employees can log in here."},
                status=status.HTTP_403_FORBIDDEN
            )

        refresh = RefreshToken.for_user(employee)

        return Response({
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "employee_no": employee.employee_no,
        }, status=status.HTTP_200_OK)

class EmployeeRegistrationView(APIView):
    def post(self, request):
        # Get data from request
        first_name = request.data.get('first_name')
        middle_name = request.data.get('middle_name')
        last_name = request.data.get('last_name')
        email = request.data.get('email')
        mobile_number = request.data.get('mobile_number')
        password = request.data.get('password')
        confirm_password = request.data.get('confirm_password')
        position_id = request.data.get('position_id')
        
        # Validation
        if not all([first_name, last_name, email, mobile_number, password, confirm_password, position_id]):
            return Response(
                {"error": "All fields are required"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if password != confirm_password:
            return Response(
                {"error": "Passwords do not match"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Check if email already exists
        if Employee.objects.filter(email=email).exists():
            return Response(
                {"error": "Email already registered"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            # Get position
            position = Position.objects.get(position_id=position_id)
        except Position.DoesNotExist:
            return Response(
                {"error": "Invalid position"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            # Create employee
            employee = Employee.objects.create(
                first_name=first_name,
                middle_name=middle_name or '',
                last_name=last_name,
                email=email,
                mobile_number=mobile_number,
                password=password,  # Will be hashed by the save method
                position=position,
                isVerified=False,  # New registrations are not verified
                isArchived=False,
                employee_id=email.split('@')[0]  # Generate employee_id from email
            )
            
            return Response({
                "message": "Registration successful! Please wait for admin verification to log in.",
                "employee_no": employee.employee_no,
                "email": employee.email
            }, status=status.HTTP_201_CREATED)
        
        except Exception as e:
            return Response(
                {"error": f"Registration failed: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

class SuperAdminLoginView(APIView):
    def post(self, request):
        employee_id = request.data.get('employee_id')
        password = request.data.get('password')
        intended_role = request.data.get('role') # From Pat

        if not employee_id or not password:
            return Response(
                {"error": "Employee ID and password required"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            employee = Employee.objects.get(employee_id=employee_id, isArchived=False)
        except Employee.DoesNotExist:
            return Response(
                {"error": "Invalid credentials"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        if not check_password(password, employee.password):
            return Response(
                {"error": "Invalid credentials"},
                status=status.HTTP_401_UNAUTHORIZED
            )
        
        user_role = employee.role.role_name if employee.role else "User"
        
        if user_role != "Super Admin":
            return Response(
                {"error": "Access denied. Only Super Admins can log in here."}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        refresh = RefreshToken.for_user(employee)

        return Response({
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "employee_no": employee.employee_no,
        }, status=status.HTTP_200_OK)

class ModeratorLoginView(APIView):
    def post(self, request):
        employee_id = request.data.get('employee_id')
        password = request.data.get('password')
        intended_role = request.data.get('role') # From Pat

        if not employee_id or not password:
            return Response(
                {"error": "Employee ID and password required"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            employee = Employee.objects.get(employee_id=employee_id, isArchived=False)
        except Employee.DoesNotExist:
            return Response(
                {"error": "Invalid credentials"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        if not check_password(password, employee.password):
            return Response(
                {"error": "Invalid credentials"},
                status=status.HTTP_401_UNAUTHORIZED
            )
        
        user_role = employee.role.role_name if employee.role else "User"
        
        if user_role != "Admin":
            return Response(
                {"error": "Access denied. Only Moderators can log in here."}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        refresh = RefreshToken.for_user(employee)

        return Response({
            "refresh": str(refresh),
            "access": str(refresh.access_token),
            "employee_no": employee.employee_no,
        }, status=status.HTTP_200_OK)

class ForgotPasswordView(APIView):
    def post(self, request):
        email = request.data.get('email')

        try:
            employee = Employee.objects.get(email=email, isArchived=False)
        except Employee.DoesNotExist:
            return Response(
                {"error": "If this email exists, an OTP will be sent."},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Generate a 7-digit OTP
        otp_code = str(random.randint(1000000, 9999999))
        expires_at = timezone.now() + timedelta(minutes=15)

        # Save to database
        PasswordResetOTP.objects.create(
            employee=employee,
            otp_code=otp_code,
            expires_at=expires_at,
        )

        # Send to Email
        try:
            send_mail(
                subject='AAI-BPAT System - Password Reset OTP',
                message=f'Hello,\n\nYour One-Time Password (OTP) for resetting your account password is: {otp_code}\n\nThis code will expire in 15 minutes. If you did not request this, please ignore this email.\n\nThank you,\nAAI-BPAT Admin',
                from_email=settings.EMAIL_HOST_USER,
                recipient_list={email},
                fail_silently=False
            )
            return Response(
                {"message": "OTP send successfully"},
                status=status.HTTP_200_OK
            )
        except Exception as e:
            return Response(
                {"error": "Failed to send email."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        
class VerifyOTPView(APIView):
    def post(self, request):
        email = request.data.get('email')
        otp_code = request.data.get('otp_code')

        try:
            employee = Employee.objects.get(email=email)

            otp_record = PasswordResetOTP.objects.filter(
                employee=employee,
                otp_code=otp_code,
                isVerified=False
            ).latest('created_at')

            if not otp_record.is_valid():
                return Response(
                    {"error": "OTP has expired"},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            otp_record.is_verified = True
            otp_record.save()

            return Response(
                {"message": "OTP verified successfully"},
                status=status.HTTP_200_OK
            )
        
        except (Employee.DoesNotExist, PasswordResetOTP.DoesNotExist):
            return Response(
                {"error": "Invalid OTP or Email"},
                status=status.HTTP_400_BAD_REQUEST
            )

class ResetPasswordView(APIView):
    def post(self, request):
        email = request.data.get('email')
        otp_code = request.data.get('otp_code')
        new_password = request.data.get('password')

        try:
            employee = Employee.objects.get(email=email)
            
            otp_record = PasswordResetOTP.objects.get(
                employee=employee,
                otp_code=otp_code,
                isVerified=True,
            )

            if not otp_record.is_valid():
                return Response(
                    {"error": "OTP has expired, please request a new one."},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            employee.password = new_password
            employee.save()

            PasswordResetOTP.objects.filter(employee=employee).delete()

            return Response(
                {"messsage": "Password reset successfully."},
                status=status.HTTP_200_OK
            )
        
        except (Employee.DoesNotExist, PasswordResetOTP.DoesNotExist):
            return Response(
                {"error": "Invalid request or unverified OTP"},
                status=status.HTTP_400_BAD_REQUEST
            )

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_employee_profile(request):
    emp = request.user
    return Response({
        "employee_id": emp.employee_id,
        "first_name": emp.first_name,
        "middle_name": emp.middle_name,
        "last_name": emp.last_name,
        "email": emp.email,
        "mobile_number": emp.mobile_number,
        "gender": emp.gender,
        "position": emp.position.position_type if emp.position else "N/A",
        "department": emp.position.department.dept_name if emp.position else "N/A",
        "role": emp.role.role_name if emp.role else "User",
    })

@api_view(['GET'])
def get_departments(request):
    """Get all departments with their associated positions"""
    departments = Department.objects.all()
    data = []
    for dept in departments:
        positions = Position.objects.filter(department=dept)
        data.append({
            "label": dept.dept_name,
            "value": f"dept-{dept.dept_id}",
            "positions": [
                {
                    "label": pos.position_type,
                    "value": f"pos-{pos.position_id}"
                }
                for pos in positions
            ]
        })
    return Response(data)

@api_view(['GET'])
def get_positions_by_department(request, dept_id):
    """Get positions for a specific department"""
    try:
        department = Department.objects.get(dept_id=dept_id)
        positions = Position.objects.filter(department=department)
        data = [
            {
                "label": pos.position_type,
                "value": f"pos-{pos.position_id}"
            }
            for pos in positions
        ]
        return Response(data)
    except Department.DoesNotExist:
        return Response(
            {"error": "Department not found"},
            status=status.HTTP_404_NOT_FOUND
        )