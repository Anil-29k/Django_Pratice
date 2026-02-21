from django.db import models
from courses.models import Course
class Assignment(models.Model):

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="assignments"
    )

    title = models.CharField(max_length=200)
    due_date = models.DateTimeField()

    def __str__(self):
        return self.title