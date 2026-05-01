from django.db import models


class Student(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    roll_number = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    department = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    address = models.TextField(blank=True)
    enrolled_date = models.DateField(auto_now_add=True)
    photo = models.ImageField(upload_to='student_photos/', blank=True, null=True)

    def __str__(self):
        return f"{self.roll_number} - {self.name}"

    class Meta:
        ordering = ['roll_number']


class Attendance(models.Model):
    STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendances')
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)

    def __str__(self):
        return f"{self.student.name} - {self.date} - {self.status}"

    class Meta:
        unique_together = ('student', 'date')
        ordering = ['-date']


class Mark(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='marks')
    subject = models.CharField(max_length=100)
    marks_obtained = models.FloatField()
    total_marks = models.FloatField(default=100)
    exam_date = models.DateField()

    def percentage(self):
        return round((self.marks_obtained / self.total_marks) * 100, 2)

    def grade(self):
        p = self.percentage()
        if p >= 90:
            return 'A+'
        elif p >= 80:
            return 'A'
        elif p >= 70:
            return 'B'
        elif p >= 60:
            return 'C'
        elif p >= 50:
            return 'D'
        else:
            return 'F'

    def __str__(self):
        return f"{self.student.name} - {self.subject} - {self.marks_obtained}"

    class Meta:
        ordering = ['-exam_date']
