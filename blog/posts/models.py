from django.db import models 
from django.utils import timezone

# Create your models here.

class Post(models.Model): 
    title = models.CharField(max_length=100)
    body = models.CharField(max_length=1_000_000) 
    created_at = models.DateTimeField(default=timezone.now, blank=True) 
    updated_at = models.DateTimeField(auto_now=True)  