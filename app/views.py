from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator

from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Category, Product, Image, Order, Comment
from .serializers import (
    CategorySerializer,
    ProductSerializer,
    ImageSerializer,
    OrderSerializer,
    CommentSerializer
)
from .permissions import IsOwnerOrReadOnly

@method_decorator(cache_page(60 * 5), name='list')
class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    @action(detail=True, methods=['get'])
    def products(self, request, pk=None):
        category = self.get_object()
        products = category.products.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)


class ProductViewSet(ModelViewSet):
    serializer_class = ProductSerializer

    def get_queryset(self):
        return Product.objects.select_related(
            'category'
        ).prefetch_related(
            'images', 'comments'
        )

    @action(detail=True, methods=['get'])
    def images(self, request, pk=None):
        product = self.get_object()
        serializer = ImageSerializer(product.images.all(), many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def comments(self, request, pk=None):
        product = self.get_object()
        serializer = CommentSerializer(product.comments.all(), many=True)
        return Response(serializer.data)



class ImageViewSet(ModelViewSet):
    queryset = Image.objects.all()
    serializer_class = ImageSerializer


class OrderViewSet(ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(
            user=self.request.user
        )

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class CommentViewSet(ModelViewSet):
    serializer_class = CommentSerializer
    permission_classes = [IsOwnerOrReadOnly]

    def get_queryset(self):
        return Comment.objects.select_related('user', 'product')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
