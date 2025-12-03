
""" from django import forms
from .models import Student

class SignupForm(forms.ModelForm):
    confirm_password = forms.CharField(widget=forms.PasswordInput(), required=True)

    class Meta:
        model = Student
        fields = ['full_name', 'email', 'password','confirm_password']
        widgets = {
            'password': forms.PasswordInput()
        }

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if Student.objects.filter(email=email).exists():
            raise forms.ValidationError("Email already exists")
        return email

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if not password or not confirm_password:
            raise forms.ValidationError("Password fields cannot be empty")

        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match") """



# accounts/forms.py

from django import forms
from django.core.validators import RegexValidator, MinLengthValidator

strong_password = RegexValidator(
    regex=r'^(?=.*[A-Za-z])(?=.*\d)(?=.*[@$!%*#?&]).{8,}$',
    message="Password must have letters, a number, a special char, and be 8+ chars."
)

class SignupForm(forms.Form):
    username = forms.CharField(
        max_length=150,
        validators=[RegexValidator(r'^[\w.@+-]+$', "Only letters, digits and @/./+/-/_")],
        required=True,
        help_text="Enter a unique username"
    )
    email = forms.EmailField(
        required=True,
        help_text="We'll never share your email."
    )
    password = forms.CharField(
        widget=forms.PasswordInput,validators=[MinLengthValidator(8), strong_password],
        min_length=8,
        help_text="At least 8 characters."
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput
    )


