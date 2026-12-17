from django.db import models
from cloudinary.models import CloudinaryField

# Create your models here.


class Method(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    short_description = models.TextField()
    content = models.TextField()
    image = CloudinaryField('image', blank=True)


def __str__(self):
    return self.title
