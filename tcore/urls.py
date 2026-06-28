from django.urls import path
from .views import CategoryDetailView, IndexView,AboutsView,ServiceView,BlogView,ContactView,BlogDetailView,BlogSearchView,PageDetailView


urlpatterns = [
 path('',IndexView.as_view(),name='index'),
 path('abouts',AboutsView.as_view(),name='about'),
 path('service',ServiceView.as_view(),name='service'),
 path('blog',BlogView.as_view(),name='blog'),
 path('blogs/<slug:slug>/',BlogDetailView.as_view(),name="blog-details"),
 path('category/<slug:slug>/',CategoryDetailView.as_view(),name="category-details"),
 path('search/',BlogSearchView.as_view(),name='blog-search'),
 path('pages/<slug:slug>/',PageDetailView.as_view(),name="page-detail"),
 path('contact',ContactView.as_view(),name='contact')
 
 
 
 
]

 