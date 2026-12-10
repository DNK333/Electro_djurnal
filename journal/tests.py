from django.contrib.auth.models import Group, User
from rest_framework.test import APITestCase

from .models import Grade, Student, StudyGroup, Subject


class GradeApiTests(APITestCase):
    def setUp(self):
        self.teacher = User.objects.create_user(username='teacher', password='pass')
        self.teacher.groups.add(Group.objects.get(name='Teacher'))
        self.student_user = User.objects.create_user(username='student', password='pass')
        self.other_user = User.objects.create_user(username='other', password='pass')
        group, _ = StudyGroup.objects.get_or_create(name='CS-1')
        self.student = Student.objects.create(user=self.student_user, group=group)
        other_student = Student.objects.create(user=self.other_user, group=group)
        self.subject = Subject.objects.create(name='Mathematics')
        self.own_grade = Grade.objects.create(student=self.student, subject=self.subject, value=5)
        Grade.objects.create(student=other_student, subject=self.subject, value=3)

    def test_student_sees_only_own_grades(self):
        self.client.force_authenticate(self.student_user)

        response = self.client.get('/api/grades/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual([item['id'] for item in response.data], [self.own_grade.id])

    def test_student_cannot_create_grade(self):
        self.client.force_authenticate(self.student_user)

        response = self.client.post('/api/grades/', {
            'student': self.student.id,
            'subject': self.subject.id,
            'value': 5,
        })

        self.assertEqual(response.status_code, 403)

    def test_teacher_can_create_valid_grade(self):
        self.client.force_authenticate(self.teacher)

        response = self.client.post('/api/grades/', {
            'student': self.student.id,
            'subject': self.subject.id,
            'value': 4,
        })

        self.assertEqual(response.status_code, 201)

    def test_teacher_cannot_create_grade_above_five(self):
        self.client.force_authenticate(self.teacher)

        response = self.client.post('/api/grades/', {
            'student': self.student.id,
            'subject': self.subject.id,
            'value': 7,
        })

        self.assertEqual(response.status_code, 400)

    def test_student_average_uses_only_own_grades(self):
        self.client.force_authenticate(self.student_user)

        response = self.client.get('/api/grades/average/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data[0]['average'], 5.0)
