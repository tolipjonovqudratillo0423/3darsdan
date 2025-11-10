from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=50, unique=True,verbose_name="Kategoriya nomi")
    slug = models.SlugField(max_length=50, unique=True,verbose_name="Slug (URL uchun)")
    desc = models.TextField(blank=True,null=True,verbose_name="Tavsif")
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"
        ordering = ['name']

    def __str__(self):
        return self.name
    

class House(models.Model):
    title = models.CharField(max_length=150)
    desc = models.TextField()
    price = models.PositiveIntegerField(default=1)
    image = models.FileField(upload_to="house/" , blank=True, null=True)
    category = models.ForeignKey(Category,on_delete=models.CASCADE,related_name='properties')
    bedroom = models.PositiveIntegerField(default=1)
    bathroom = models.PositiveIntegerField(default=1)
    area = models.PositiveIntegerField(default=100)
    floor = models.PositiveBigIntegerField(default=1)
    parking = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    is_published = models.BooleanField(default=True)
    is_recommended = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Uy'
        verbose_name_plural = "Uylar"
        ordering = ['-created_at',]
    def __str__(self):
        return self.title
        
