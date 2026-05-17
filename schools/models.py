from django.db import models

# Create your models here.
class School(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField(default="")
    contact = models.TextField(default="")
    description = models.TextField(default="")
    website = models.URLField(default="", max_length=200)

    def __str__(self):
        return self.name  # this will display the school name in admin

class Major(models.Model):
    name = models.CharField(max_length=100)
    school = models.ForeignKey(School, on_delete=models.CASCADE, related_name='majors')
    duration = models.IntegerField()
    description = models.TextField(blank=True)
    points_last_year = models.IntegerField(null=True, blank=True)
    def __str__(self):
        return self.name  # this will display the school name in admin
