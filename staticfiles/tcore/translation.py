from modeltranslation.translator import register,TranslationOptions
from .models import About, Page,Service,Category,Blog,Setting


@register(About)
class AboutTranslationOptions(TranslationOptions):
    fields=('title','content',)

@register(Service)
class ServiceTranslationOptions(TranslationOptions):
    fields=('title','content',)

@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields=('name',)

@register(Blog)
class BlogTranslationOotions(TranslationOptions):
    fields=('title','content',)

@register(Setting)
class SettingTranslationOptions(TranslationOptions):
    fields=('title','description','keywords',)

@register(Page)
class PageTranslationOptions(TranslationOptions):
    fields=('title','content',)