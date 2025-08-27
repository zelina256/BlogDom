from django.db import models
from django_ckeditor_5.fields import CKEditor5Field
from django.utils.safestring import mark_safe


# Create your models here.
class Article(models.Model):
    article_slug = models.SlugField(unique=True, null=True, blank=True)
    article_meta_keywords = models.CharField(max_length=300, null=True, blank=True)
    article_meta_descriptions = models.CharField(max_length=300, null=True, blank=True)
    article_title = models.CharField(max_length=500, null=True, blank=True)
    article_image = models.ImageField(upload_to="blog/")
    article_infos = CKEditor5Field(
        "Article", config_name="extends", null=True, blank=True
    )

    def __str__(self):
        return f"{self.article_slug}"
