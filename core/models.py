from django.db import models

class Appointment(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    gym_name = models.CharField(max_length=100)
    preferred_time = models.DateTimeField()
    message = models.TextField(blank=True, null=True) # Új mező
    created_at = models.DateTimeField(auto_now_add=True)

    def __clstr__(self):
        return f"{self.name} - {self.gym_name}"