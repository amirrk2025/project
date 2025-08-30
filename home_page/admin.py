from django.contrib import admin
from .models import *

@admin.register(HeroSection)
class HeroSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active')
    list_editable = ('is_active',)

@admin.register(AboutUs)
class AboutUsAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active')
    list_editable = ('is_active',)

@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active')
    list_editable = ('is_active',)

@admin.register(SuccessStory)
class SuccessStoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'is_active')
    list_editable = ('is_active',)

@admin.register(PricingPlan)
class PricingPlanAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'period', 'is_featured', 'is_active')
    list_editable = ('is_featured', 'is_active')

@admin.register(Statistic)
class StatisticAdmin(admin.ModelAdmin):
    list_display = ('total_sales', 'total_revenue', 'customer_earnings', 'updated_at')
    readonly_fields = ('updated_at',)

    def has_add_permission(self, request):
        # فقط یک رکورد می‌تواند وجود داشته باشد
        return not Statistic.objects.exists()

