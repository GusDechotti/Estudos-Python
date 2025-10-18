from django.db import models

# Create your models here.
class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    column = models.CharField(
        max_length=5,
        choices=[
            ('TODO', 'To Do'),
            ('DOING', 'Doing'),
            ('DONE', 'Done')
        ],
        default='TODO'
    )