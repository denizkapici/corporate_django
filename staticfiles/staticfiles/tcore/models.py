from django.db import models
from ckeditor.fields import RichTextField
from django.urls import reverse
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _
from taggit.managers import TaggableManager
# Create your models here.


class Contact(models.Model):
    full_name=models.CharField(max_length=100,verbose_name=_("Ad soyad"))
    phone=models.CharField(max_length=15,verbose_name=_("Telefon Numarasi"))
    email=models.EmailField()
    message=models.TextField(verbose_name=_("Mesaj"))


class About(models.Model):
    title=models.CharField(max_length=200)
    content=RichTextField()

class Service(models.Model):
    title=models.CharField(max_length=200)
    content=RichTextField()
    slug=models.SlugField(max_length=200,blank=True,editable=False)

    def save(self,*args,**kwargs):
        if not self.slug:
            self.slug=slugify(self.title)
        super(Service,self).save(*args,**kwargs)

class Slider(models.Model):
    title=models.CharField(max_length=200)
    image=models.ImageField(upload_to='slider')

class Category(models.Model):
    name=models.CharField(max_length=200)
    slug=models.SlugField(max_length=100,unique=True,blank=True,editable=False)
    def save(self,*args,**kwargs):
        if not self.slug:
            self.slug=slugify(self.name)
        super(Category,self).save(*args,**kwargs)
    def __str__(self):
        return self.name

class Blog(models.Model):
    title=models.CharField(max_length=200)
    image=models.ImageField(upload_to='blog')
    content=RichTextField()
    category=models.ForeignKey(Category , on_delete=models.CASCADE)
    views=models.IntegerField(default=0)
    slug=models.SlugField(max_length=200,unique=True,blank=True,editable=False)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    tags=TaggableManager()

    def save(self,*args,**kwargs):
        if not self.slug:
            self.slug=slugify(self.title)
        super(Blog,self).save(*args,**kwargs)
    def __str__(self):
        return self.title
    

class Setting(models.Model):
    logo_1=models.ImageField(upload_to='dimg',null=True,blank=True)
    logo_2=models.ImageField(upload_to='dimg',null=True,blank=True)
    title=models.CharField(max_length=255)
    description=models.CharField(max_length=255)
    keywords=models.CharField(max_length=255)
    phone_fixed=models.CharField(max_length=15)
    phone_model=models.CharField(max_length=15)
    fax=models.CharField(max_length=15)
    email=models.EmailField()
    city=models.CharField(max_length=50)
    district=models.CharField(max_length=50)
    address=models.TextField()
    postal_code=models.CharField(max_length=10)
    facebook_url=models.URLField(max_length=255)
    twitter_url=models.URLField(max_length=255)
    instagram_url=models.URLField(max_length=255)
    youtube_url=models.URLField(max_length=255)

class Page(models.Model):
    title=models.CharField(max_length=200,verbose_name=("Başlık"))
    content=RichTextField(verbose_name=_("İçerik"))
    slug=models.SlugField(max_length=200,blank=True,editable=False)

    def get_absolute_url(self):
        return reverse('page-detail',kwargs={'slug':self.slug})

    def save(self,*args,**kwargs):
        if not self.slug:
            self.slug=slugify(self.title)
        super(Page,self).save(*args,**kwargs)

    

