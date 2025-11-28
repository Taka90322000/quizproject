from django.db import models
from accounts.models import CustomUser


# Create your models here.

class QuizList(models.Model):
    user = models.ForeignKey(CustomUser, verbose_name="ユーザー", on_delete=models.CASCADE)

    title = models.CharField(verbose_name="問題リスト", max_length=50)

    description = models.CharField(verbose_name="説明", max_length=100, blank=True)

    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Quiz(models.Model):
    quizlist = models.ForeignKey(QuizList, verbose_name='問題リスト', on_delete=models.CASCADE, related_name="quiz")

    question = models.TextField(verbose_name="問題", max_length=500)

    answer = models.CharField(verbose_name="答え", max_length=50)

    select1 = models.CharField(verbose_name="間違い1", max_length=50)

    select2 = models.CharField(verbose_name="間違い2", max_length=50)

    select3 = models.CharField(verbose_name="間違い3", max_length=50)

    knowledge = models.TextField(verbose_name="解説", max_length=500, blank=True, null=True)

    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.question
    
class History(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    quizlist = models.ForeignKey(QuizList, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.user)