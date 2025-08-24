from django.urls import path

from .views import MovieCreateView, MovieDeleteView, MovieUpdateView 
from .views import MovieListView, MovieRetrieveView

urlpatterns = [
   path('movie/', MovieListView.as_view(), name='movie_list'),
   path('movie/create/', MovieCreateView.as_view(), name='movie-create'),
   path('movies/<int:pk>/', MovieRetrieveView.as_view(), name= 'movie-retrieve'),
   path('movie/<int:pk>/update/', MovieUpdateView.as_view(), name='movie_update'),
   path('movie/<int:pk>/delete/', MovieDeleteView.as_view(), name='movie_delete'),
]