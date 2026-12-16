\
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction


class HeartSpaceUserCreationForm(UserCreationForm):

    def clean_password1(self):
        password = self.cleaned_data.get('password1')

        if password:
            if len(password) < 6:
                raise ValidationError(
                    'Your password must contain at least 6 characters.'
                )

            if not any(char.isupper() for char in password):
                raise ValidationError(
                    'Your password must contain at least one uppercase letter.'
                )

            if not any(
                not char.isalnum() and not char.isspace()
                for char in password
            ):
                raise ValidationError(
                    'Your password must contain at least one special character.'
                )

        return password


def register(request):
    if request.method == 'POST':
        form = HeartSpaceUserCreationForm(request.POST)

        if form.is_valid():
            try:
                with transaction.atomic():
                    user = form.save()

                login(request, user)
                return redirect('dashboard')

            except IntegrityError:
                form.add_error(
                    'username',
                    'This username is already taken. Please choose another.'
                )

    else:
        form = HeartSpaceUserCreationForm()

    return render(request, 'accounts/register.html', {
        'form': form
    })


def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')

            user = authenticate(
                request,
                username=username,
                password=password
            )

            if user is not None:
                login(request, user)

                if user.is_superuser:
                    return redirect('/admin/')

                return redirect('dashboard')

    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {
        'form': form
    })


def user_logout(request):
    logout(request)
    return redirect('home')
