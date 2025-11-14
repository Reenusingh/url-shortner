from django.db import models
import string, random
# Create your models here.


def generate_unique_slug():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=7))


    
class ShortURL(models.Model):
    original_url = models.URLField()
    short_code = models.CharField(max_length=10, default=generate_unique_slug, unique=True)
    craeted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.short_code} -> {self.original_url}"
    
    