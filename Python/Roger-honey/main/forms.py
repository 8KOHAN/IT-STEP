from django import forms

from .models import Complaint


class ComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = (
            "full_name",
            "email",
            "phone",
            "topic",
            "order_number",
            "message",
        )
        labels = {
            "full_name": "Ваше ім'я",
            "email": "Електронна пошта",
            "phone": "Телефон (необов'язково)",
            "topic": "Тема скарги",
            "order_number": "Номер замовлення (необов'язково)",
            "message": "Опишіть, що сталося",
        }
        help_texts = {
            "order_number": "Допоможе швидше знайти замовлення, якщо воно є.",
            "message": "Опишіть ситуацію якомога конкретніше.",
        }
        widgets = {
            "full_name": forms.TextInput(attrs={
                "class": "complaint-control",
                "placeholder": "Як до вас звертатися",
                "autocomplete": "name",
                "maxlength": 120,
            }),
            "email": forms.EmailInput(attrs={
                "class": "complaint-control",
                "placeholder": "you@example.com",
                "autocomplete": "email",
            }),
            "phone": forms.TelInput(attrs={
                "class": "complaint-control",
                "placeholder": "+380 ...",
                "autocomplete": "tel",
                "maxlength": 32,
            }),
            "topic": forms.Select(attrs={"class": "complaint-control complaint-select"}),
            "order_number": forms.TextInput(attrs={
                "class": "complaint-control",
                "placeholder": "Наприклад, RH-1024",
                "maxlength": 64,
            }),
            "message": forms.Textarea(attrs={
                "class": "complaint-control complaint-textarea",
                "placeholder": "Розкажіть про проблему, дату події та інші важливі деталі...",
                "rows": 6,
            }),
        }

    def clean_full_name(self):
        full_name = self.cleaned_data["full_name"].strip()
        if len(full_name) < 2:
            raise forms.ValidationError("Вкажіть ім'я щонайменше з двох символів.")
        return full_name

    def clean_message(self):
        message = self.cleaned_data["message"].strip()
        if len(message) < 10:
            raise forms.ValidationError("Опишіть ситуацію трохи детальніше — щонайменше 10 символів.")
        return message
