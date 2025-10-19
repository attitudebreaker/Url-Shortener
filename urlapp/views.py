from django.shortcuts import render
import uuid
from .models import LinkInfo
from django.http import HttpResponse
from django.shortcuts import redirect, get_object_or_404
from django.core.validators import URLValidator
from django.core.exceptions import ValidationError

def index(request):
    return render(request, 'index.html')

def create(request):
    if request.method == "POST":
        link = request.POST.get('link')
        
        return JsonResponse(link, safe=False)
    

def add(request):
    if request.method == 'POST':
        link = request.POST['link']
        if not link:
            return HttpResponse("Please enter a valid URL", status=400)
        

    validate = URLValidator()
    try:
        validate(link)
    except ValidationError:
        return HttpResponse("Please enter a valid URL", status=400)



    existing = LinkInfo.objects.filter(link=link).first()
    if existing:
        return HttpResponse(existing.link_id)


    link_id = str(uuid.uuid4())[:5]
    new_link = LinkInfo(link=link, link_id=link_id)
    new_link.save()
    return HttpResponse(link_id)

    

def go(request,pk):
    link=get_object_or_404(LinkInfo,link_id=pk)
    return redirect(link.link)