from django.db.models import Prefetch
from rest_framework.viewsets import ModelViewSet

from foods.serializers import FoodListSerializer, FoodSerializer
from foods.models import FoodCategory, Food

class FoodCategoryViewSet(ModelViewSet):
    queryset = FoodCategory.objects.all()
    serializer_class = FoodListSerializer

    def get_queryset(self):
        return FoodCategory.objects.prefetch_related(
            Prefetch(
                "foods",
                queryset=Food.objects.filter(is_publish=True)
            )
        )

class FoodViewSet(ModelViewSet):
    queryset = Food.objects.all()
    serializer_class = FoodSerializer
