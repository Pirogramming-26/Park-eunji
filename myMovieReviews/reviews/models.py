from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Director(models.Model):
    name = models.CharField('이름', max_length=50)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '감독'
        verbose_name_plural = '감독'


class Review(models.Model):
    GENRE_CHOICES = [
        ('action', '액션'),
        ('drama', '드라마'),
        ('comedy', '코미디'),
        ('romance', '로맨스'),
        ('thriller', '스릴러'),
        ('horror', '공포'),
        ('sf', 'SF'),
        ('fantasy', '판타지'),
        ('animation', '애니메이션'),
    ]

    title = models.CharField('영화 제목', max_length=100)
    release_year = models.PositiveIntegerField('개봉 년도')
    director = models.ForeignKey(
        Director,
        on_delete=models.CASCADE,
        related_name='reviews',
        verbose_name='감독',
    )
    actors = models.CharField('주연', max_length=200)
    genre = models.CharField('장르', max_length=20, choices=GENRE_CHOICES)
    rating = models.DecimalField(
        '별점',
        max_digits=2,
        decimal_places=1,
        validators=[MinValueValidator(0), MaxValueValidator(5)],
        help_text='0.0 ~ 5.0',
    )
    running_time = models.PositiveIntegerField('러닝타임', help_text='분 단위 (예: 148)')
    content = models.TextField('리뷰 내용')

    def __str__(self):
        return self.title

    def running_time_display(self):
        hours = self.running_time // 60
        minutes = self.running_time % 60
        return f'{hours}시간 {minutes}분'

    class Meta:
        verbose_name = '리뷰'
        verbose_name_plural = '리뷰'
