from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth import get_user_model

from .models import Grade, StudyGroup, Student, Subject


class StudentInline(admin.StackedInline):
	model = Student
	extra = 0


@admin.register(StudyGroup)
class StudyGroupAdmin(admin.ModelAdmin):
	list_display = ('name',)
	search_fields = ('name',)


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
	list_display = ('name',)
	search_fields = ('name',)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
	list_display = ('user', 'group')
	list_filter = ('group',)
	search_fields = ('user__username', 'user__first_name', 'user__last_name')


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
	list_display = ('student', 'subject', 'value', 'date')
	list_filter = ('subject', 'date')
	search_fields = ('student__user__last_name',)


User = get_user_model()


class UserAdminWithStudentInline(UserAdmin):
	inlines = (StudentInline,)


if User not in admin.site._registry:
	admin.site.register(User, UserAdminWithStudentInline)
