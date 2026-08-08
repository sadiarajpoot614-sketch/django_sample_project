from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm


def home(request):
    form = ContactForm()

    return render(request, "pages/home.html", {"form": form})


def about(request):
    return render(request, "pages/about.html")


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Thank you! Your message has been saved successfully."
            )
            return redirect("home")
    else:
        form = ContactForm()

    return render(request, "pages/contact.html", {"form": form})