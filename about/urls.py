from django.urls import path
from . import views

urlpatterns=[
    path('about/',views.about,name='about'),
    # path('base/',views.base,),
    path('',views.home,name='home'),
    path('projects/',views.projects,name='projects'),
    path('contact/',views.contact,name='contact'),
]