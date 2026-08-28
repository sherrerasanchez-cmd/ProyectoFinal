from django import forms
from .models import Tarea

class TareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        fields = ['tarea']
        widgets = {
            'tarea': forms.TextInput(attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'Escribe el nombre de la tarea...'
            }),
        }