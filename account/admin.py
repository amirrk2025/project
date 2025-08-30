from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User  # مدل کاربر سفارشی شما


class CustomUserAdmin(UserAdmin):
    # لیست فیلدهایی که در صفحه لیست کاربران نمایش داده می‌شود
    list_display = ('username', 'email', 'phone', 'is_active', 'is_staff', 'is_superuser', 'date_joined')

    # فیلدهای قابل جستجو
    search_fields = ('username', 'email', 'phone')

    # فیلترهای موجود
    list_filter = ('is_active', 'is_staff', 'is_superuser', 'date_joined')

    # ترتیب نمایش
    ordering = ('-date_joined',)

    # تنظیمات صفحه ویرایش کاربر
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('اطلاعات شخصی', {'fields': ('email', 'phone', 'first_name', 'last_name')}),
        ('دسترسی‌ها', {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
        }),
        ('تاریخ‌ها', {'fields': ('last_login', 'date_joined')}),
    )

    # تنظیمات صفحه ایجاد کاربر
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'phone', 'password1', 'password2'),
        }),
    )


# ثبت مدل کاربر با ادمین سفارشی
admin.site.register(User, CustomUserAdmin)


