from django.db import models

class infotable(models.Model):
    fullname = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobile = models.CharField(max_length=15)
    password = models.CharField(max_length=128)

    def __str__(self):
        return self.fullname