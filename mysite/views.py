from django.shortcuts import render,redirect
from django.shortcuts import HttpResponse
from django.contrib.auth.forms import UserCreationForm , AuthenticationForm
from django.contrib.auth import login
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from .middlewares import auth ,guest
from .models import Course
from .models import Image
from .forms import ImageForm
from .models import category
from .forms import ContactForm


@auth
def contactus(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid:
            form.save()
            return redirect("Home")
    form = ContactForm()
    return render(request, "contact-us.html", {"form": form})


@guest
def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request,user)
            return redirect("Home")
    else:
        form = UserCreationForm()

    return render(request,'signup.html',{'form':form})  
@guest
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request.POST, data=request.POST)
        if form.is_valid():
            user = form.get_user()  
            login(request,user)
            return redirect("Home")
        else:
            form = AuthenticationForm()
            return render(request,"login.html",{"User":"Username or Password Incorrect",'form':form})
    else:
        form = AuthenticationForm()
        return render(request,'login.html',{'form':form})  


@auth
def logou(request):
    logout(request)
    return redirect("register_views")


@auth
def Home(request):
    categorys = category.objects.all()
    categoryID = request.GET.get("Category")
    if categoryID:
        Courses = Course.objects.filter(sub_category=categoryID)
    else:
        Courses = Course.objects.all()

    Data = {"Course": Courses,
            "category" : categorys,
            }
    return render(request,"home.html",Data)

@auth
def Blog(request):
    if request.method == "POST":
        Photo = ImageForm(request.POST, request.FILES)
        if Photo.is_valid():
            image = Photo.save(commit=False)
            image.user = request.user  
            image.username = request.user.username 
            image.save() 
    photo = ImageForm()
    img = Image.objects.all()
    return render(request, "Blog.html", {'img': img, 'Photo': photo})


@auth
def AboutUs(request):
    return render(request,"AboutUs.html")