from django.db import models

# Create your models here.
class Category(models.Model):
    title=models.CharField(max_length=100)
    image=models.ImageField(upload_to="Cat_Image",null=True)
    def __str__(self):
        return self.title
    
class MOMO(models.Model):
    name=models.CharField(max_length=100)
    cat=models.ForeignKey(Category, on_delete=models.CASCADE,related_name="items")
    price=models.DecimalField(max_digits=8, decimal_places=2)
    image=models.ImageField(upload_to="MOMO_Image")
    
class Get_In_Touch(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone=models.CharField(max_length=100)
    message = models.TextField()
    
class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    image=models.ImageField(upload_to="MOMO_Image")
    message = models.TextField()
    is_active=models.BooleanField(default=True)
    current_date=models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.name
    

