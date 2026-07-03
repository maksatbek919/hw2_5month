from rest_framework.generics import ListAPIView, CreateAPIView,\
RetrieveAPIView, UpdateAPIView, DestroyAPIView
from rest_framework.viewsets import ModelViewSet
from app.settings.models import Category, Product
from app.settings.serializers import CategorySerializers, ProductSerializer

class CategoryAPIView(ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializers

class ProductViewSet(ModelViewSet):
    queryset = Product.objects.prefetch_related('product_image').all()
    serializer_class = ProductSerializer