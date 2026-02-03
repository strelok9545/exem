from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Cart, CartItem, Product
from .serializers import CartSerializer, CartItemSerializer

from .models import *
from .serializers import *


class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAdminUser]

    @action(detail=True, methods=['get'])
    def products(self, request, pk=None):
        products = Product.objects.filter(category_id=pk)
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)


@method_decorator(cache_page(60*5), name='list')
class ProductViewSet(ModelViewSet):
    queryset = Product.objects.select_related('category')\
                              .prefetch_related('images', 'comments')
    serializer_class = ProductSerializer


class ImageViewSet(ModelViewSet):
    queryset = Image.objects.all()
    serializer_class = ImageSerializer


class CommentViewSet(ModelViewSet):
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = 'slug'
   

    def get_queryset(self):
        return Comment.objects.filter(product_id=self.kwargs['product_pk'])

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ProductLikeView(APIView):
    permission_classes = [IsAuthenticated]


    def post(self, request, pk):
        ProductLike.objects.get_or_create(
            user=request.user,
            product_id=pk
        )
        return Response({"liked": True})

    def delete(self, request, pk):
        ProductLike.objects.filter(
            user=request.user,
            product_id=pk
        ).delete()
        return Response({"liked": False})



class CartView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        cart, created = Cart.objects.get_or_create(user=request.user)
        serializer = CartSerializer(cart)
        return Response(serializer.data)

    def post(self, request):
        product_id = request.data.get('product')
        quantity = request.data.get('quantity', 1)
        cart, created = Cart.objects.get_or_create(user=request.user)
        product = Product.objects.get(id=product_id)
        item, created = CartItem.objects.get_or_create(cart=cart, product=product)
        item.quantity = quantity
        item.save()
        return Response({"success": True})

    def delete(self, request):
        product_id = request.data.get('product')
        cart = Cart.objects.get(user=request.user)
        item = CartItem.objects.filter(cart=cart, product_id=product_id)
        item.delete()
        return Response({"deleted": True})
