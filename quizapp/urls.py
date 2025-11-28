from django.urls import path
from . import views

# URLconfのURLパターンを逆引きできるようにアプリ名を登録
app_name = 'quizapp'

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('quiz/<int:list_id>/', views.QuizView.as_view(), name='quiz'),
    path('myquizlist/', views.MyQuizListView.as_view(), name='myquizlist'),
    path('create/quizlist/', views.CreateQuizlistView.as_view(), name='createquizlist'),
    path("quizlist/<int:pk>/", views.QuizlistEditView.as_view(), name="quizlist_edit"),
    path("quizlist/<int:pk>/delete/", views.QuizlistDeleteView.as_view(), name="quizlist_delete"),
    path("quiz/<int:pk>/create/", views.QuizCreateView.as_view(), name="quiz_create"),
    path("quiz/<int:pk>/edit/", views.QuizEditView.as_view(), name="quiz_edit"),
    path("quiz/<int:pk>/delete/", views.QuizDeleteView.as_view(), name="quiz_delete"),
    path('contact/', views.ContactView.as_view(), name='contact'),
    
]
