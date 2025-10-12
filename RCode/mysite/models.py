from django.db import models
from django.core.validators import EmailValidator

# Create your models here.
class category(models.Model):
    name = models.CharField(max_length=150)

    def __str__(self):
        return self.name


class sub_category(models.Model):
    name = models.CharField(max_length=150)
    category = models.ForeignKey(category, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


class Course(models.Model):
    category = models.ForeignKey(
        category, on_delete=models.CASCADE, null=False, default=" "
    )
    sub_category = models.ForeignKey(
        sub_category, on_delete=models.CASCADE, null=False, default=" "
    )
    image = models.ImageField(upload_to="myimage")
    name = models.CharField(max_length=150)
    desc = models.CharField(max_length=100)
    pdf = models.FileField(upload_to="File")
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name
    

class Image(models.Model):
    photo = models.ImageField(upload_to="myimage")
    desc = models.CharField(max_length=300)
    date = models.DateField(auto_now_add=True)
    username = models.CharField(max_length=100,default="guest")

    def __str__(self):
        return self.username
    

class Contact(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(validators=[EmailValidator()])
    subject = models.CharField(max_length=100)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name}"