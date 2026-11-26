from django.contrib import admin
from .models import Lesson, StudyGroup


@admin.register(StudyGroup)
class StudyGroupAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'group', 'date', 'start_time', 'end_time')
    list_filter = ('date', 'group')
    search_fields = ('title', 'group__name')
