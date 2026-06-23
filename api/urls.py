from django.urls import path
from .views import add_match, get_matches,top_score,delete_match, update_match,search_match

urlpatterns = [
    path('add/', add_match),
    path('list/', get_matches),
    path('top/', top_score),
    path('delete/<int:id>/', delete_match),
    path('update/<int:id>/', update_match),
    path('search/', search_match),
]