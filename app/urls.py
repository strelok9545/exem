from django.urls import path 
from.views import CategoryViewSet, ProductViewSet ,ImageViewSet,OrderViewSet,CommentViewSet

urlpatterns = [
   path('categories/', CategoryViewSet.as_view({'get': 'list', 'post': 'create'})),
   path('products/', ProductViewSet.as_view({'get': 'list', 'post': 'create'})),
   path('images/', ImageViewSet.as_view({'get': 'list', 'post': 'create'})),
   path('orders/', OrderViewSet.as_view({'get': 'list', 'post': 'create'})),
   path('comments/', CommentViewSet.as_view({'get': 'list', 'post': 'create'})),
]
