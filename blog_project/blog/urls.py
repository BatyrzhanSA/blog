from django.urls import path
from .views import (
    ArticleListView,
    ArticleDetailView,
    ArticleCreateView,
    ArticleUpdateView,
    ArticleDeleteView,
    signup,
)

urlpatterns = [
    path('', ArticleListView.as_view(), name='home'),
    
    path('signup/', signup, name='signup'),
    
    path('article/<int:pk>/', ArticleDetailView.as_view(), name='article_detail'),
    path('post/new/', ArticleCreateView.as_view(), name='article_new'),
    path('article/<int:pk>/edit/', ArticleUpdateView.as_view(), name='article_edit'),
    path('article/<int:pk>/delete/', ArticleDeleteView.as_view(), name='article_delete'),
]