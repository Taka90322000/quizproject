from django.shortcuts import render
from django.views.generic import TemplateView, ListView, FormView, DeleteView, CreateView, UpdateView
from .models import QuizList, Quiz, History
from .forms import CreateQuizlistForm, CreateQuizForm, ContactForm
from django.urls import reverse_lazy
from django.contrib import messages
from django.shortcuts import get_object_or_404
from django.core.mail import EmailMessage
import random

class IndexView(ListView):
    template_name = "index.html"
    queryset = QuizList.objects.order_by('-date')
    context_object_name = 'records'

class QuizView(ListView):
    template_name = 'quiz-basic.html'
    model = Quiz


    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        list_id = self.kwargs['list_id']
        quiz_list = get_object_or_404(QuizList, id=list_id)
        if self.request.user.is_authenticated:
            history = History(user=self.request.user,quizlist=quiz_list)
            history.save()
        quizDatalist = []
        quizDataobject = self.model.objects.filter(quizlist=quiz_list)
        for quizData in quizDataobject:
            rd = random.randint(0,3)
            if rd == 0:            
                quizDatalist.append({
                    "question": quizData.question,
                    "select1": quizData.answer,
                    "select2": quizData.select1,
                    "select3": quizData.select2,
                    "select4": quizData.select3,
                    "knowledge": quizData.knowledge,
                    "correct": rd}
                    )
            elif rd == 1:         
                quizDatalist.append({
                    "question": quizData.question,
                    "select1": quizData.select1,
                    "select2": quizData.answer,
                    "select3": quizData.select2,
                    "select4": quizData.select3,
                    "knowledge": quizData.knowledge,
                    "correct": rd})
            elif rd == 2:         
                quizDatalist.append({
                    "question": quizData.question,
                    "select1": quizData.select1,
                    "select2": quizData.select2,
                    "select3": quizData.answer,
                    "select4": quizData.select3,
                    "knowledge": quizData.knowledge,
                    "correct": rd})
            elif rd == 3:         
                quizDatalist.append({
                    "question": quizData.question,
                    "select1": quizData.select1,
                    "select2": quizData.select2,
                    "select3": quizData.select3,
                    "select4": quizData.answer,
                    "knowledge": quizData.knowledge,
                    "correct": rd})
                    
        ctx["quizDatalist"] = quizDatalist
        ctx["quizlist"] = QuizList.objects.filter(id=list_id).first()
        return ctx
    
class MyQuizListView(ListView):
    template_name = "myquizlist.html"

    def get_queryset(self):
        queryset = QuizList.objects.filter(user=self.request.user).order_by('-date')
        return queryset
    
class CreateQuizlistView(CreateView):
    template_name = "quizlist_create.html"
    form_class = CreateQuizlistForm
    success_url = reverse_lazy("quizapp:myquizlist")

    def form_valid(self, form):
        # comit_FalseにしてPOSTされたデータを取得
        postdata = form.save(commit=False)
        # 投稿ユーザーのidを取得してモデルのuserフィールドに格納
        postdata.user = self.request.user
        # 投稿データをデータベースに登録
        postdata.save()
        # 成功メッセージ
        messages.success(self.request, 'リストが作成されました。')
        # 戻り値はスーパークラスのform_valid()の戻り値(HttpResponseRedirect)
        return super().form_valid(form)
    
class QuizlistDeleteView(DeleteView):
    model = QuizList
    template_name = "quizlist_delete.html"
    success_url = reverse_lazy("quizapp:myquizlist")

    def delete(self, request, *args, **kwargs):
        return super().delete(request, *args, **kwargs)
    
class QuizlistEditView(ListView):
    template_name = "quizlist_edit.html"
    
    def get_queryset(self):
        queryset = Quiz.objects.filter(quizlist__id=self.kwargs['pk'])
        return queryset
    
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['list'] = get_object_or_404(QuizList, pk=self.kwargs['pk'])
        return ctx
    
class QuizCreateView(CreateView):
    template_name = "quiz_create.html"
    form_class = CreateQuizForm
    success_url = reverse_lazy("quizapp:quizlist_edit")

    def form_valid(self, form):
        list_id = self.kwargs['pk']
        quiz_list = get_object_or_404(QuizList, pk=list_id)

        # FKをセット
        quiz = form.save(commit=False)
        quiz.quizlist = quiz_list
        quiz.save()

        return super().form_valid(form)

    def get_success_url(self):
        list_id = self.kwargs['pk']   # URLから取得
        return reverse_lazy('quizapp:quizlist_edit', kwargs={'pk': list_id})
    
class QuizEditView(UpdateView):
    template_name = "quiz_edit.html"
    model = Quiz
    form_class = CreateQuizForm

    def get_success_url(self):
        # 編集後は元のクイズリスト編集ページへ戻る
        list_id = self.object.quizlist.id
        return reverse_lazy("quizapp:quizlist_edit", kwargs={'pk': list_id})
    
class QuizDeleteView(DeleteView):
    model = Quiz
    template_name = "quiz_delete.html"

    def delete(self, request, *args, **kwargs):
        return super().delete(request, *args, **kwargs)
    
    def get_success_url(self):
        # 削除後は元のクイズリスト編集ページへ戻る
        list_id = self.object.quizlist.id
        return reverse_lazy("quizapp:quizlist_edit", kwargs={'pk': list_id})
    
class ContactView(FormView):
    '''問い合わせページを表示するビュー

    フォームで入力されたデータを取得し、メールの作成と送信を行う
    '''
    # contact.htmlをレンダリングする
    template_name = 'contact.html'
    # クラス変数form_classにforms.pyで定義したContactFormを設定
    form_class = ContactForm
    # 送信完了後にリダイレクトするページ
    success_url = reverse_lazy('quizapp:contact')

    # フォームから送信が行われたときに実行する関数
    def form_valid(self, form):
        '''FormViewクラスのform_valid()をオーバーライド

        フォームのバリデーションを通過したデータがPOSTされたときに呼ばれる
        メール送信を行う

        parameters:
            form(object): ContactFormのオブジェクト
        Return:
            HttpResponseRedirectのオブジェクト
            オブジェクトをインスタンス化するとsuccess_urlで
            設定されているURLにリダイレクトされる
        '''

        # フォームに入力されたデータをフィールド名を指定して取得
        # cleaned_data 正しく処理・整えられたデータ
        name = form.cleaned_data['name']
        email = form.cleaned_data['email']
        title = form.cleaned_data['title']
        message = form.cleaned_data['message']

        ''' メール送信するための準備 '''
        # メールのタイトルの書式を設定
        subject = f'お問い合わせ: {title}'
        # フォームの入力データの書式を設定
        message = \
            f'送信者名: {name}\nメールアドレス: {email}\n タイトル:{title}\n メッセージ:\n{message}'
        # メールの送信元のアドレス
        from_email = 'utm2577247@stu.o-hara.ac.jp'
        # 送信先のメールアドレス
        to_list = [email]
        # EmailMessageオブジェクトを生成
        message = EmailMessage(subject=subject,
                               body=message,
                               from_email=from_email,
                               to=to_list,
                               )
        # EmailMessageクラスのsend()でメールサーバーからメールを送信
        message.send()
        # 送信完了後に表示するメッセージ
        messages.success(
            self.request, 'お問い合わせは正常に送信されました。')
        # 戻り値はスーパークラスのform_valid()の戻り値(HttpResponseRedirect)
        return super().form_valid(form)