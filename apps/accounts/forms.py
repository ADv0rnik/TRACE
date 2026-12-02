from django import forms
from django.contrib.auth.forms import UserChangeForm, UserCreationForm

from .models import User, UserRole


class ManagerUserCreateForm(UserCreationForm):
    email = forms.EmailField(required=False, widget=forms.EmailInput(attrs={"class": "form-control"}))
    role = forms.ChoiceField(choices=UserRole.Role.choices, widget=forms.Select(attrs={"class": "form-select"}))

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if not isinstance(field.widget, (forms.Select, forms.CheckboxInput)):
                field.widget.attrs.setdefault("class", "form-control")


class ManagerUserUpdateForm(UserChangeForm):
    password = None
    role = forms.ChoiceField(choices=UserRole.Role.choices, widget=forms.Select(attrs={"class": "form-select"}))

    class Meta:
        model = User
        fields = ("username", "email", "is_active")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if name == "is_active":
                field.widget.attrs["class"] = "form-check-input"
            elif name != "role":
                field.widget.attrs["class"] = "form-control"
        self.fields["role"].initial = self.instance.role_name or UserRole.Role.ENGINEER

    def clean(self):
        cleaned_data = super().clean()
        next_role = cleaned_data.get("role")
        next_active = cleaned_data.get("is_active")
        user = self.instance

        if user.is_superuser and (next_role != UserRole.Role.MANAGER or not next_active):
            raise forms.ValidationError("A superuser cannot be demoted or deactivated here.")

        if user.is_manager and (next_role != UserRole.Role.MANAGER or not next_active):
            another_active_manager = (
                User.objects.filter(is_active=True, role_profile__role=UserRole.Role.MANAGER)
                .exclude(pk=user.pk)
                .exists()
            )
            another_active_superuser = (
                User.objects.filter(is_active=True, is_superuser=True).exclude(pk=user.pk).exists()
            )
            if not another_active_manager and not another_active_superuser:
                raise forms.ValidationError("The last active manager cannot be demoted or deactivated.")
        return cleaned_data
