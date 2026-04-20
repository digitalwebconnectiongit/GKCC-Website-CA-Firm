from django.db import models
from ckeditor.fields import RichTextField

class Item(models.Model):
    name = models.CharField(max_length=200)
    description = RichTextField()

    def __str__(self):
        return self.name





class Category(models.Model):
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Blog(models.Model):
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='blogs')
    blog_name = models.CharField(max_length=255)
    user_name = models.CharField(max_length=255)
    date = models.DateTimeField(auto_now_add=True)
    description = RichTextField()
    blog_top_image_1 = models.ImageField(upload_to='blog_images/top_images/')
    blog_top_image_2 = models.ImageField(upload_to='blog_images/top_images/', blank=True, null=True)
    blog_top_image_3 = models.ImageField(upload_to='blog_images/top_images/', blank=True, null=True)
    blog_top_image_4 = models.ImageField(upload_to='blog_images/top_images/', blank=True, null=True)
    blog_top_image_5 = models.ImageField(upload_to='blog_images/top_images/', blank=True, null=True)
    views = models.IntegerField(default=0)  # Add this line to track the number of views

    def __str__(self):
        return self.blog_name



class BlogContent(models.Model):
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE, related_name='contents')
    title = models.CharField(max_length=255, blank=True, null=True)
    image = models.ImageField(upload_to='blog_images/content_images/', blank=True, null=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.blog_name





class team(models.Model):
    image = models.ImageField(upload_to='team_members/', blank=True, null=True)
    name = models.CharField(max_length=100, blank=True, null=True)
    position = models.CharField(max_length=100, blank=True, null=True)
    qualification = models.CharField(max_length=100, blank=True, null=True)
    experience  = models.CharField(max_length=100, blank=True, null=True)
    discription = models.CharField(max_length=100, blank=True, null=True)
    instagram_link = models.CharField(max_length=500)
    facebook_link = models.CharField(max_length=500)
    linkdeen_link = models.CharField(max_length=500)
    company_link = models.CharField(max_length=500)

    def __str__(self):
        return self.name



class team_associates(models.Model):
    image = models.ImageField(upload_to='team_associates/', blank=True, null=True)
    name = models.CharField(max_length=100, blank=True, null=True)
    position = models.CharField(max_length=100, blank=True, null=True)
    qualification = models.CharField(max_length=100, blank=True, null=True)
    experience  = models.CharField(max_length=100, blank=True, null=True)
    discription = models.CharField(max_length=100, blank=True, null=True)
    instagram_link = models.CharField(max_length=500)
    facebook_link = models.CharField(max_length=500)
    linkdeen_link = models.CharField(max_length=500)
    company_link = models.CharField(max_length=500)

    def __str__(self):
        return self.name




class industry(models.Model):
    industry_image_logo = models.ImageField(upload_to='industry/', blank=True, null=True)
    industry_name = models.CharField(max_length=100, blank=True, null=True)
    industry_description = models.TextField(blank=True, null=True)
    industry_link = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.industry_name

class services(models.Model):
    service_image = models.ImageField(upload_to='service_image/', blank=True, null=True)
    service_name = models.CharField(max_length=500, blank=True, null=True)
    service_desctiption = RichTextField() 
    service_user_name = models.CharField(max_length=500, blank=True, null=True)
    service_date = models.CharField(max_length=500, blank=True, null=True)
    service_links = models.CharField(max_length=500, blank=True, null=True)

    def __str__(self):
        return self.service_name






class Career(models.Model):
    post_name = models.CharField(max_length=500, blank=True, null=True)
    start_date = models.CharField(max_length=500, blank=True, null=True)
    end_date = models.CharField(max_length=500, blank=True, null=True)
    post_discription = models.TextField()
    post_links = models.CharField(max_length=2000, blank=True, null=True)
     
    def __str__(self):
        return self.post_name
  


