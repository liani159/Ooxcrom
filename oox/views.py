from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import TemplateView, FormView, CreateView
from .forms import SignupForm, LoginForm, PDFUploadForm
from django.contrib.auth import login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.files.storage import default_storage
from django.http import JsonResponse
from .rag_pipeline import create_retriever_from_pdf
from .rag_chain import build_rag_chain


# Create your views here.
class HomeView(TemplateView):
    template_name = "oox/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["upload_form"] = PDFUploadForm()
        return context

    def post(self, request, *args, **kwargs):
        action = request.POST.get("action")

        # UPLOAD PDF
        if action == "upload" and request.FILES.get("file"):
            pdf = request.FILES["file"]
            path = default_storage.save(f"uploads/{pdf.name}", pdf)

            request.session["pdf_path"] = path

            return JsonResponse({
                "message": f"{pdf.name} chargé avec succès"
            })

        # QUESTION RAG
        if action == "ask":
            question = request.POST.get("question")
            pdf_path = request.session.get("pdf_path")

            if not pdf_path:
                return JsonResponse({
                    "error": "Veuillez d'abord charger un PDF"
                })

            # À adapter à ton RAG réel
            relative_path = request.session["pdf_path"]
            absolute_path = default_storage.path(relative_path)

            retriever = create_retriever_from_pdf(absolute_path)
            rag_chain = build_rag_chain(retriever)

            answer = rag_chain.invoke(question)
            return JsonResponse({
                "question": question,
                "answer": answer
            })

        return JsonResponse({"error": "Action invalide"}, status=400)


class SignupView(CreateView):
    form_class = UserCreationForm
    template_name = "oox/signup.html"
    success_url = reverse_lazy('oox:login')

class LoginView(FormView):
    template_name = "oox/login.html"
    form_class = LoginForm
    success_url = reverse_lazy("oox:home")
    
    def form_valid(self, form):
        login(self.request, form.user)
        return super().form_valid(form)


class LogoutView(TemplateView):
    def get(self, request, *args, **kwargs):
        logout(request)
        return redirect("oox:home")
    