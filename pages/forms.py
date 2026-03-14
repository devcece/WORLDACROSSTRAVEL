from django import forms    
from .models import pages

class PageForm(forms.ModelForm):
    class Meta:
        model = pages
        fields = ['title', 'content', 'slug']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'content': forms.Textarea(attrs={'class': 'form-control'}),
            'slug': forms.TextInput(attrs={'class': 'form-control'}),
        }
        
    