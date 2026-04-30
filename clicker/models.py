from django.db import models

# Create your models here.
from django.db import models

class Counter(models.Model):
    count = models.IntegerField(default=0)