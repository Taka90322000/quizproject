from django.contrib import admin
from .models import Quiz, QuizList, History

class QuizListAdmin(admin.ModelAdmin):
    # レコード一覧にidとtitleを設定
    list_display = ('id', 'title')
    # 表示するカラムにリンクを設定
    list_display_links = ('id', 'title')

class QuizAdmin(admin.ModelAdmin):
    # レコード一覧にidとtitleを設定
    list_display = ('id', 'question')
    # 表示するカラムにリンクを設定
    list_display_links = ('id', 'question')

class HistoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'quizlist', 'date')

admin.site.register(QuizList, QuizListAdmin)
admin.site.register(Quiz, QuizAdmin)
admin.site.register(History, HistoryAdmin)