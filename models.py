from django.db import models
from django_quill.fields import QuillField

# Create your models here.
class Post(models.Model):
    subject = models.CharField(max_length=200)
    content = QuillField()