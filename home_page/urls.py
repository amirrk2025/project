from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'hero', views.HeroSectionViewSet, basename='hero')
router.register(r'about', views.AboutUsViewSet, basename='about')
router.register(r'features', views.FeatureViewSet, basename='features')
router.register(r'success-stories', views.SuccessStoryViewSet, basename='success-stories')
router.register(r'pricing', views.PricingPlanViewSet, basename='pricing')
router.register(r'stats', views.StatisticViewSet, basename='stats')

urlpatterns = [
    path('', include(router.urls)),
]

