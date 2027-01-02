from django.conf import settings
from django.db import models


class DevTool(models.Model):
    name = models.CharField('이름', max_length=50)
    kind = models.CharField('종류', max_length=50)
    content = models.TextField('설명')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = '개발툴'
        verbose_name_plural = '개발툴'


class Idea(models.Model):
    title = models.CharField('제목', max_length=100)
    image = models.ImageField('이미지', upload_to='ideas/')
    content = models.TextField('내용')
    interest = models.PositiveIntegerField('관심도', default=0)
    devtool = models.ForeignKey(
        DevTool,
        on_delete=models.SET_NULL,
        null=True,
        related_name='ideas',
        verbose_name='개발툴',
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = '아이디어'
        verbose_name_plural = '아이디어'


class IdeaStar(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='stars',
        verbose_name='사용자',
    )
    idea = models.ForeignKey(
        Idea,
        on_delete=models.CASCADE,
        related_name='stars',
        verbose_name='아이디어',
    )

    def __str__(self):
        return f'{self.user} - {self.idea}'

    class Meta:
        verbose_name = '찜'
        verbose_name_plural = '찜'
        constraints = [
            models.UniqueConstraint(fields=['user', 'idea'], name='unique_idea_star'),
        ]
