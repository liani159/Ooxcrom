from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class PDFFile(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    file = models.FileField(upload_to="pdfs/")
    updloaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.file.name 