from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.views import View


class IndexView(View):
    def get(self, request):
        return render(request, "calydesk/index.html")
