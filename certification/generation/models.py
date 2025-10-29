from django.db import models
import random
# Create your models here.
from django.db import models


def generate_unique_id(self,id):
        while True:
            new_id = str(random.randint(10**9, 10**10 - 1))  # ensures 10 digits
            if not Courses.objects.filter(id=new_id).exists():
                return new_id


class Courses(models.Model):
    course_name = models.CharField(max_length=300)
    certificate_template = models.ManyToManyField("Template",null=True, blank=True)
    course_id = models.CharField(unique=True,editable=False,blank=True)
    course_students = models.ManyToManyField("Students",related_name="students")

    def save(self, *args, **kwargs):
        if not self.course_id:
            self.course_id = generate_unique_id(self,self.course_id)
        super().save(*args, **kwargs)

    

    def __str__(self):
        return self.course_name 


class Template(models.Model):
    template_name = models.CharField(max_length=250)
    course=models.ManyToManyField("Courses",related_name="Course_Name",blank=True,null=True)
    template_file = models.FileField(upload_to='certificate_templates/')
    template_id = models.CharField(max_length=100, null=True,blank=True,editable=False,unique=True)

    def save(self, *args, **kwargs):
        if not self.template_id:
            self.template_id = generate_unique_id(self,self.template_id)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.template_name


class Students(models.Model):
    name= models.CharField(max_length=50)
    email = models.EmailField(max_length=254)
    student_id = models.CharField(unique=True, editable=False,blank=True)
    courses = models.ManyToManyField("Courses",null=True,blank=True)

    def save(self, *args, **kwargs):
        if not self.student_id:
            self.student_id = generate_unique_id(self,self.student_id)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class GeneratedCertificate(models.Model):
    template = models.ForeignKey(Template, on_delete=models.CASCADE,related_name="template")
    recipient = models.ForeignKey(Students, on_delete=models.CASCADE,related_name="student")
    course_name = models.ForeignKey(Courses, on_delete=models.CASCADE)
    issue_date = models.DateField()
    # qr_code = models.ImageField(upload_to='qr_codes/', blank=True)
    certificate_file = models.FileField(upload_to="generated_certificates/", blank=True)
    certificate_code = models.CharField(max_length=100, unique=True,blank=True,editable=False)
    created_at = models.DateTimeField(auto_now_add=True)


    def save(self, *args, **kwargs):
        if not self.certificate_code:
            self.certificate_code = generate_unique_id(self,self.certificate_code)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.recipient.name} - {self.course_name}"
