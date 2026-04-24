from django.db import models

# Create your models here.
class Todo(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    #check if the field is completed or not, default is false
    completed = models.BooleanField(default=False)
    dl= models.DateTimeField(auto_now_add=True)#automatic

    def __str__(self):
        return self.title
