from django.db import models

# Create your models here.
class Game(models.Model):
    title = models.CharField('タイトル', max_length=200)
    genre = models.CharField('ジャンル', max_length=100)
    price = models.IntegerField('価格',)
    description = models.TextField('説明', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title