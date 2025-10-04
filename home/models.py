from django.db import models

# Create your models here.
class Contact(models.Model):
    name = models.CharField(max_length=122)
    email = models.EmailField(null=True, blank=True)
    phone = models.CharField(max_length=122, null=True, blank=True)
    date = models.DateField() 
    desc = models.CharField(default="No description",max_length=212)

    def __str__(self):
        return self.name
    