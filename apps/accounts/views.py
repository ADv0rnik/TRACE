from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ManagerUserCreateForm, ManagerUserUpdateForm
from .models import User, UserRole
from .permissions import manager_required


@manager_required
def user_list(request):
    users = User.objects.select_related("role_profile").order_by("username")
    return render(request, "accounts/user_list.html", {"users": users})


@manager_required
def user_create(request):
    form = ManagerUserCreateForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            user = form.save()
            UserRole.objects.update_or_create(
                user=user,
                defaults={"role": form.cleaned_data["role"]},
            )
        messages.success(request, f"User {user.username} was created.")
        return redirect("accounts:user_list")
    return render(request, "accounts/user_form.html", {"form": form, "title": "New user"})


@manager_required
def user_update(request, pk):
    user = get_object_or_404(User.objects.select_related("role_profile"), pk=pk)
    form = ManagerUserUpdateForm(request.POST or None, instance=user)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            updated_user = form.save()
            UserRole.objects.update_or_create(
                user=updated_user,
                defaults={"role": form.cleaned_data["role"]},
            )
        messages.success(request, f"User {updated_user.username} was updated.")
        return redirect("accounts:user_list")
    return render(
        request,
        "accounts/user_form.html",
        {"form": form, "title": f"User: {user.username}", "editing": True},
    )
