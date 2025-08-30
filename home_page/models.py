from django.db import models
from django.utils.translation import gettext_lazy as _

class HeroSection(models.Model):
    title = models.CharField(_("عنوان"), max_length=200)
    description = models.TextField(_("توضیحات"))
    image = models.ImageField(_("تصویر"), upload_to='hero/')
    is_active = models.BooleanField(_("فعال"), default=True)

    class Meta:
        verbose_name = _("بخش هیرو")
        verbose_name_plural = _("بخش‌های هیرو")

class AboutUs(models.Model):
    title = models.CharField(_("عنوان"), max_length=200)
    description = models.TextField(_("توضیحات"))
    image = models.ImageField(_("تصویر"), upload_to='about/')
    video_url = models.URLField(_("لینک ویدیو"), blank=True)
    is_active = models.BooleanField(_("فعال"), default=True)

    class Meta:
        verbose_name = _("درباره ما")
        verbose_name_plural = _("درباره ما")

class Feature(models.Model):
    title = models.CharField(_("عنوان"), max_length=100)
    description = models.TextField(_("توضیحات"))
    icon = models.CharField(_("آیکون"), max_length=50, help_text="نام آیکون از کتابخانه مانند font-awesome")
    is_active = models.BooleanField(_("فعال"), default=True)

    class Meta:
        verbose_name = _("ویژگی")
        verbose_name_plural = _("ویژگی‌ها")

class SuccessStory(models.Model):
    name = models.CharField(_("نام فرد"), max_length=100)
    role = models.CharField(_("سمت/شغل"), max_length=100)
    testimonial = models.TextField(_("تجربه موفق"))
    image = models.ImageField(_("تصویر"), upload_to='success_stories/')
    is_active = models.BooleanField(_("فعال"), default=True)

    class Meta:
        verbose_name = _("تجربه موفق")
        verbose_name_plural = _("تجربه‌های موفق")

class PricingPlan(models.Model):
    name = models.CharField(_("نام پلن"), max_length=100)
    price = models.DecimalField(_("قیمت"), max_digits=10, decimal_places=2)
    period = models.CharField(_("دوره"), max_length=50, default="ماهانه")
    features = models.TextField(_("ویژگی‌ها"), help_text="هر ویژگی در یک خط")
    is_featured = models.BooleanField(_("پلن ویژه"), default=False)
    is_active = models.BooleanField(_("فعال"), default=True)

    class Meta:
        verbose_name = _("پلن قیمت‌گذاری")
        verbose_name_plural = _("پلن‌های قیمت‌گذاری")

class Statistic(models.Model):
    total_sales = models.PositiveIntegerField(_("تعداد کل فروش"), default=0)
    total_revenue = models.DecimalField(_("درآمد کل"), max_digits=15, decimal_places=2, default=0)
    customer_earnings = models.DecimalField(_("درآمد مشتریان"), max_digits=15, decimal_places=2, default=0)
    updated_at = models.DateTimeField(_("آخرین بروزرسانی"), auto_now=True)

    class Meta:
        verbose_name = _("آمار")
        verbose_name_plural = _("آمارها")

    def save(self, *args, **kwargs):
        # فقط یک رکورد می‌تواند وجود داشته باشد
        self.__class__.objects.exclude(id=self.id).delete()
        super().save(*args, **kwargs)



