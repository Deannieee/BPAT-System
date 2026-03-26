from django.urls import path
from .views import *

urlpatterns = [
    path('login/', EmployeeLoginView.as_view(), name='employee_login'),

    path('register/', EmployeeRegistrationView.as_view(), name='employee_register'),

    path('admin-login/', SuperAdminLoginView.as_view(), name='admin_login'),

    path('moderator-login/', ModeratorLoginView.as_view(), name='moderator_login'),

    path('forgot-password/', ForgotPasswordView.as_view(), name='forgot-password'),

    path('verify-otp/', VerifyOTPView.as_view(), name='verify-otp'),

    path('reset-password/', ResetPasswordView.as_view(), name='reset-password'),

    path('me/', get_employee_profile, name='employee_profile'),

    path('departments/', get_departments, name='get_departments'),

    path('departments/<int:dept_id>/positions/', get_positions_by_department, name='get_positions'),
]
