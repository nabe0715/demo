from django import forms
from .models import Game

class GameForm(forms.ModelForm):
    class Meta:
        model = Game
        fields = ['title', 'genre', 'price', 'description']
        labels = {
            'title': 'タイトル',
            'genre': 'ジャンル',
            'price': '価格',
            'description': '説明'
        }
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4})
        }

