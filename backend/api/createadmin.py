from api.models import Employee, UserRole, Department, Position
from django.contrib.auth.hashers import make_password

role, _ = UserRole.objects.get_or_create(role_name="Super Admin")
dept, _ = Department.objects.get_or_create(dept_name="Information Technology")
pos, _ = Position.objects.get_or_create(position_type="Backend Developer", department=dept)

# Create the admin employee
Employee.objects.create(
    email="sample@gmail.com",
    password=make_password("12345678"),
    first_name="John",
    middle_name="Denver",
    last_name="Smith",
    gender="Male",
    employee_id="20260309",
    mobile_number="09123456789",
    position=pos,
    role=role,
    isArchived=False,
    isVerified=True,
)