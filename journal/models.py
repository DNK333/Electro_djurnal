from django.conf import settings
from django.db import models
from django.utils import timezone


class StudyGroup(models.Model):
	name = models.CharField('название', max_length=100, unique=True)

	class Meta:
		verbose_name = 'учебная группа'
		verbose_name_plural = 'учебные группы'
		ordering = ['name']

	def __str__(self):
		return self.name


class Subject(models.Model):
	name = models.CharField('название', max_length=100, unique=True)

	class Meta:
		verbose_name = 'предмет'
		verbose_name_plural = 'предметы'
		ordering = ['name']

	def __str__(self):
		return self.name


class Student(models.Model):
	user = models.OneToOneField(
		settings.AUTH_USER_MODEL,
		on_delete=models.CASCADE,
		related_name='student_profile',
		verbose_name='пользователь',
	)
	group = models.ForeignKey(
		StudyGroup,
		on_delete=models.PROTECT,
		related_name='students',
		verbose_name='группа',
	)

	class Meta:
		verbose_name = 'студент'
		verbose_name_plural = 'студенты'

	def __str__(self):
		return self.user.get_full_name() or self.user.get_username()


class Grade(models.Model):
	student = models.ForeignKey(
		Student,
		on_delete=models.CASCADE,
		related_name='grades',
		verbose_name='студент',
	)
	subject = models.ForeignKey(
		Subject,
		on_delete=models.PROTECT,
		related_name='grades',
		verbose_name='предмет',
	)
	value = models.PositiveSmallIntegerField('оценка')
	date = models.DateField('дата', default=timezone.localdate)

	class Meta:
		ordering = ['-date']
		verbose_name = 'оценка'
		verbose_name_plural = 'оценки'

	def __str__(self):
		return f'{self.student}: {self.subject} — {self.value}'
