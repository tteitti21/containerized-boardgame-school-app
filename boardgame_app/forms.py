from django import forms
from .models import Boardgame, Loan_record

class BoardgameForm(forms.ModelForm):
    class Meta:
        model = Boardgame
        fields = ['name','publisher','year_published','age_limit','players','play_time']
        labels = {'name':'Name','publisher':'Publisher','year_published':'Year published','age_limit':'Age limit','players':'Player count','play_time':'Play time'}
        widgets = {
            'name': forms.TextInput(attrs={'size': 30, 'placeholder': 'Boardgame name'}),
            'publisher': forms.TextInput(attrs={'size': 20, 'placeholder': 'Publisher name'}),
            'year_published': forms.NumberInput(attrs={'placeholder':"YYYY"}),
            'age_limit': forms.TextInput(attrs={'size': 3, 'placeholder': '12+'}),
            'players': forms.TextInput(attrs={'size': 3, 'placeholder': '2-5'}),
            'play_time': forms.TextInput(attrs={'size': 7,'placeholder': "30 min"})
        }

class LoanForm(forms.ModelForm):
    class Meta:
        model = Loan_record
        fields = ['message']
        labels = {'message': 'Loan time'}
        widgets = {'message': forms.TextInput(attrs={'size': 10, 'placeholder': "7 days"}),}

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Loan_record
        fields = ['message']
        labels = {'message': 'Write a review'}
        widgets = {'message': forms.Textarea(attrs={'placeholder': 'Review for the game'}),}