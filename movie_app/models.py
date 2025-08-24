from django.db import models

# Create your models here.
class Movie(models.Model):
    title = models.CharField(max_length=50, null=False) 
    description = models.TextField(null=True)
    release_date = models.IntegerField()
    active = models.BooleanField(default=True,null=False)

    def __str__(self):
        return self.title