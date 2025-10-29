# signals.py

from django.db.models.signals import m2m_changed
from django.dispatch import receiver
from .models import Courses, GeneratedCertificate
from .certificate_utils import generate_certificate_pdf
from django.utils import timezone

@receiver(m2m_changed, sender=Courses.course_students.through)
def generate_certificates_on_students_added(sender, instance, action, pk_set, **kwargs):
    if action == 'post_add':
        students = instance.course_students.filter(pk__in=pk_set)
        templates = instance.certificate_template.all()

        for student in students:
            if GeneratedCertificate.objects.filter(recipient=student, course_name=instance).exists():
                continue

            template = templates.first()
            if template:
                try:
                    certificate_file = generate_certificate_pdf(student, instance, template.template_file.path)
                    GeneratedCertificate.objects.create(
                        template=template,
                        recipient=student,
                        course_name=instance,
                        issue_date=timezone.now(),
                        certificate_file=certificate_file,
                    )
                except Exception as e:
                    print(f"[Error] {student.name}: {e}")
