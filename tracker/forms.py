from django import forms
from .models import Goal


class GoalForm(forms.ModelForm):
    class Meta:
        model = Goal
        fields = ["title"]
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "placeholder": "Новая цель (от 3 символов)...",
                    "autocomplete": "off",
                }
            )
        }

    def clean_title(self):
        title = (self.cleaned_data.get("title") or "").strip()
        if not title:
            raise forms.ValidationError("Введите название цели.")
        if len(title) < 3:
            raise forms.ValidationError("Минимум 3 символа.")
        return title