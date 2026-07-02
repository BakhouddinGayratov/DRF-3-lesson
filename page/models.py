from django.db import models

# Create your models here.



class FIFA(models.Model):
    title = models.CharField(max_length=200)
    team_count = models.IntegerField()
    host = models.CharField(max_length=200)