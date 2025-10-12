from django.contrib import admin

# Register your models here.
from .models import category
from .models import sub_category
from .models import Course
from .models import Image
from .models import Contact


# Register your models here.
admin.site.register(category)
admin.site.register(sub_category)
admin.site.register(Course)
admin.site.register(Image)
admin.site.register(Contact)
