from django.db import models

# Create your models here.
class QuestionPaper(models.Model):  # fixed: model.Model -> models.Model
    course_name = models.CharField(max_length=100)
    course_code = models.CharField(max_length=20)
    year = models.IntegerField()
    image = models.ImageField(upload_to="PYQs/images", default="")
    
    def __str__(self):
        return f"{self.course_name} - {self.year}"