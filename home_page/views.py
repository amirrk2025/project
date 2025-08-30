from rest_framework import viewsets
from .models import *
from .serializers import *
from rest_framework.permissions import IsAuthenticatedOrReadOnly

class HeroSectionViewSet(viewsets.ModelViewSet):
    queryset = HeroSection.objects.filter(is_active=True)
    serializer_class = HeroSectionSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class AboutUsViewSet(viewsets.ModelViewSet):
    queryset = AboutUs.objects.filter(is_active=True)
    serializer_class = AboutUsSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class FeatureViewSet(viewsets.ModelViewSet):
    queryset = Feature.objects.filter(is_active=True)
    serializer_class = FeatureSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class SuccessStoryViewSet(viewsets.ModelViewSet):
    queryset = SuccessStory.objects.filter(is_active=True)
    serializer_class = SuccessStorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class PricingPlanViewSet(viewsets.ModelViewSet):
    queryset = PricingPlan.objects.filter(is_active=True)
    serializer_class = PricingPlanSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class StatisticViewSet(viewsets.ModelViewSet):
    queryset = Statistic.objects.all()
    serializer_class = StatisticSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

