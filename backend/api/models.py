from django.db import models
from django.contrib.auth.hashers import make_password
from django.contrib.auth.hashers import identify_hasher
from django.utils import timezone
from datetime import timedelta

# Create your models here.

class Department(models.Model):
    dept_id = models.AutoField(primary_key=True)
    dept_name = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.dept_name}'
    
class Position(models.Model):
    position_id = models.AutoField(primary_key=True)
    position_type = models.CharField(max_length=100)

    department = models.ForeignKey(Department, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.position_type}'
    
class Job(models.Model):
    job_id = models.AutoField(primary_key=True)
    job_type = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.job_type}'
    
class UserRole(models.Model):
    role_id = models.AutoField(primary_key=True)
    role_name = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.role_name}'
    
class Employee(models.Model):
    employee_no = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=100)
    employee_id = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobile_number = models.CharField(max_length=100)
    password = models.CharField(max_length=128)
    isArchived = models.BooleanField(default=False)
    isVerified = models.BooleanField(default=False)

    position = models.ForeignKey(Position, on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE, blank=True, null=True) # Regular/Applicant/Project-based
    role = models.ForeignKey(UserRole, on_delete=models.CASCADE, blank=True, null=True) # Super Admin/Moderator/User

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    def get_username(self):
        """Return the identifying field (email in this case)."""
        return self.email
    
    @property
    def is_staff(self):
        if self.role:
            return self.role.role_name == "Super Admin"
        return False

    @property
    def is_superuser(self):
        """
        Usually same as is_staff for custom setups, 
        or check for a specific superuser flag.
        """
        return self.is_staff
    
    @property
    def is_active(self):
        return not self.isArchived
    
    @property
    def is_anonymous(self):
        return False

    @property
    def is_authenticated(self):
        return True
    
    def has_perm(self, perm, obj=None):
        """Does the user have a specific permission?"""
        return self.is_staff

    def has_module_perms(self, app_label):
        """Does the user have permissions to view the app 'app_label'?"""
        return self.is_staff

    def save(self, *args, **kwargs):
        try:
            identify_hasher(self.password)
        except ValueError:
            self.password = make_password(self.password)
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.first_name} {self.last_name}'
    
class Notification(models.Model):
    notification_id = models.AutoField(primary_key=True)
    notif_title = models.CharField(max_length=100)
    notif_message = models.CharField(max_length=100)
    isRead = models.BooleanField(default=False)

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.notif_title}'
    
class Website(models.Model):
    website_id = models.AutoField(primary_key=True)
    website_name = models.CharField(max_length=100)
    website_url = models.CharField(max_length=100)

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.website_name} - {self.website_url}'
    
class Activity(models.Model):
    activity_id = models.AutoField(primary_key=True)
    activity_name = models.CharField(max_length=100)
    activity_date = models.DateField()
    activity_time = models.TimeField()

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.activity_name}'
    
class PasswordResetOTP(models.Model):
    otp_code = models.CharField(max_length=7)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    isVerified = models.BooleanField(default=False)

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)

    def is_valid(self):
        return timezone.now() < self.expires_at
    
    def __str__(self):
        return f'{self.employee.email} - {self.otp_code}'
    
# =========================================================== #

class Category(models.Model):
    category_id = models.AutoField(primary_key=True)
    category_name = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.category_name}'
    
class CategoryType(models.Model):
    category_type_id = models.AutoField(primary_key=True)
    category_type_name = models.CharField(max_length=100)

    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.category_type_name}'
    
class Question(models.Model):
    question_id = models.AutoField(primary_key=True)
    question_en = models.CharField(max_length=100)
    question_fl = models.CharField(max_length=100)
    isArchived = models.BooleanField(default=False)

    category_type = models.ForeignKey(CategoryType, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.question_en}'
    
class ScoreType(models.Model):
    score_type_id = models.AutoField(primary_key=True)
    score_type_name = models.CharField(max_length=100)
    evaluation_type = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.score_type_name}'
    
class AssessmentPeriod(models.Model):
    period_id = models.AutoField(primary_key=True)
    start_date = models.DateField()
    end_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    status = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.start_date} - {self.end_date}'
    
class Evaluation(models.Model):
    evaluation_id = models.AutoField(primary_key=True)
    isArchived = models.BooleanField(default=False)
    isEvaluated = models.BooleanField(default=False)
    scores = models.JSONField(default=dict, blank=True)
    total_score = models.FloatField(blank=True, default=0)
    date_finished = models.DateField()
    time_finished = models.TimeField()

    evaluator = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='evaluations_given')
    evaluatee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='evaluations_received')
    score_type = models.ForeignKey(ScoreType, on_delete=models.CASCADE)
    period = models.ForeignKey(AssessmentPeriod, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def save(self, *args, **kwargs):
        if isinstance(self.scores, dict) and self.scores:
            total = sum(self.scores.values())
            count = len(self.scores)
            self.total_score = round(total / count, 2)
        else:
            self.total_score = 0
        super().save(*args, **kwargs)

    def __str__(self):
        return f'Evaluator {self.evaluator} - Evaluatee {self.evaluatee}'

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['evaluator', 'evaluatee', 'period'],
                name='unique_evaluation_per_period',
            )
        ]