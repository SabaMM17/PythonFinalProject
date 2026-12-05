from django import forms
from .models import Comment


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["rating", "text"]
        widgets = {
            "rating": forms.NumberInput(attrs={"min": 1, "max": 5, "placeholder": "1 - 5"}),
            "text": forms.Textarea(attrs={"rows": 3, "placeholder": "დაწერე შეფასება..."}),
        }