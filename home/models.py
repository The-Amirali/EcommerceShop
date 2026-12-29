from home import jalali
from django.db import models
from django.urls import reverse
# Create your models here.


class Category(models.Model):
    sub_category = models.ForeignKey('self',on_delete=models.CASCADE,related_name='scategory',null=True, blank=True)
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    is_sub = models.BooleanField(default=False)

    class Meta:
        verbose_name_plural = 'دسته بندی ها'
        verbose_name = 'دسته بندی'
        ordering = ('name',)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('home:category_filter', args=[self.slug])

class Product(models.Model):
    category = models.ManyToManyField(Category,related_name='products')
    name = models.CharField(max_length=100, verbose_name='نام کالا')
    price = models.IntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to='media/images', null=True, blank=True)
    available = models.BooleanField(default=False)
    slug = models.SlugField(max_length=100, unique=True)
    created = models.DateTimeField(auto_now_add=True)
    #created = jalali.Gregorian(models.DateTimeField(auto_now_add=True)).persian_string()
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'محصولات'
        verbose_name = 'محصول'
        ordering = ('name',)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('home:product_detail', args=[self.slug])