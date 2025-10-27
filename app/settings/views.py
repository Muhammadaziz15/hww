from rest_framework.generics import ListAPIView, CreateAPIView, UpdateAPIView,\
RetrieveAPIView, DestroyAPIView


from app.settings.models import Product
from app.settings.serilizers import ProductSerializer

class ProductListView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class PoductCteateView(CreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class PoductUpdateView(UpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class PoductRetrieveView(RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

class RoductDestroyView(DestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


