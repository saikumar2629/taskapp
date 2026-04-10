from django.db import models


class Employee(models.Model):
    name = models.CharField(max_length=100)
    # BUG: email is not unique — candidate must fix
    email = models.EmailField()
    department = models.CharField(max_length=50)
    # TODO: add created_at auto timestamp

    def __str__(self):
        return self.name


class Task(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    # BUG: no default, no choices applied — candidate must fix
    status = models.CharField(max_length=20)
    # TODO: ForeignKey to Employee, related_name='tasks', on_delete=CASCADE
    # assigned_to = ...
    due_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
