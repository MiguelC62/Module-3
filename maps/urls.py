# maps/urls.py
from django.urls import path
from . import views


urlpatterns = [
    path('', views.map_view, name='map'),
    path('api/capitals/', views.capitals_api, name='capitals_api'),
    path('api/topology/', views.topology_api, name='topology_api'),
    path("stats/", views.stats_view, name="stats"), 
]
