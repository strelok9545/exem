from django.urls import path
from .views import (CategoryViewSet, ProductViewSet, 
                    ImageViewSet, ProductLikeView,CommentViewSet, 
                    CartView)

urlpatterns = [

    path('categories/',CategoryViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('categories/<int:pk>/',CategoryViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'})),
    path('categories/<int:pk>/products/',CategoryViewSet.as_view({'get': 'products'})),
    path('products/',ProductViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('products/<slug:slug>/',ProductViewSet.as_view({'get': 'retrieve', 'put': 'update', 'delete': 'destroy'})),
    path('products/<slug:slug>/images/',ImageViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('products/<int:pk>/like/', ProductLikeView.as_view()),
    path('images/',ImageViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('products/<slug:slug>/comments/',CommentViewSet.as_view({'get': 'list', 'post': 'create'})),path('cart/', CartView.as_view()),              
]


