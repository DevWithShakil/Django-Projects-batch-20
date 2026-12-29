from django.db import models

# Create your models here.

class Task(models.Model):
    title = models.CharField("Task Title", max_length=100)
    note = models.TextField("Task Note", blank=True)
    is_done = models.BooleanField("Task Completed?", default=False)

    def __str__(self):
        return self.title
