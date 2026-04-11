from django import forms
from .models import Application

REGION_CHOICES = [
    ('', 'Select your region'),
    ('Tashkent City',    'Tashkent City'),
    ('Tashkent Region',  'Tashkent Region'),
    ('Samarkand',        'Samarkand'),
    ('Bukhara',          'Bukhara'),
    ('Fergana',          'Fergana'),
    ('Andijan',          'Andijan'),
    ('Namangan',         'Namangan'),
    ('Kashkadarya',      'Kashkadarya'),
    ('Surkhandarya',     'Surkhandarya'),
    ('Navoi',            'Navoi'),
    ('Jizzakh',          'Jizzakh'),
    ('Sirdarya',         'Sirdarya'),
    ('Khorezm',          'Khorezm'),
    ('Karakalpakstan',   'Karakalpakstan'),
]


class ApplicationForm(forms.ModelForm):
    region = forms.ChoiceField(choices=REGION_CHOICES)

    class Meta:
        model = Application
        fields = [
            'full_name', 'date_of_birth', 'phone', 'telegram',
            'region', 'school', 'preferred_committee', 'motivation',
        ]
        widgets = {
            'date_of_birth':        forms.DateInput(attrs={'type': 'date'}),
            'motivation':           forms.Textarea(attrs={'rows': 6, 'placeholder': 'Write your motivation letter here...'}),
            'full_name':            forms.TextInput(attrs={'placeholder': 'Your full name'}),
            'phone':                forms.TextInput(attrs={'placeholder': '+998 XX XXX XX XX'}),
            'telegram':             forms.TextInput(attrs={'placeholder': 'username (without @)'}),
            'school':               forms.TextInput(attrs={'placeholder': 'Your school or university'}),
            'preferred_committee':  forms.TextInput(attrs={'placeholder': 'e.g. UNSC, WHO, ECOSOC...'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            existing = field.widget.attrs.get('class', '')
            field.widget.attrs['class'] = f'form-input {existing}'.strip()
