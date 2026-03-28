from django.urls import path, include
from rest_framework.routers import DefaultRouter

from foods.views import FoodViewSet, FoodCategoryViewSet


router = DefaultRouter()
router.register(r"foods", FoodCategoryViewSet, basename="food")
router.register(r"dishes", FoodViewSet, basename="dish")

urlpatterns = [
    path("", include(router.urls)),
]
