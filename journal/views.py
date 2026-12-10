from django.db.models import Avg
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Grade
from .permissions import IsTeacherOrReadOnly
from .serializers import GradeSerializer


class GradeViewSet(viewsets.ModelViewSet):
    serializer_class = GradeSerializer
    permission_classes = (IsAuthenticated, IsTeacherOrReadOnly)

    def get_queryset(self):
        queryset = Grade.objects.select_related('student__user', 'subject')
        if self.request.user.groups.filter(name='Teacher').exists():
            return queryset
        return queryset.filter(student__user=self.request.user)

    @action(detail=False, methods=('get',))
    def average(self, request):
        averages = self.get_queryset().values(
            'subject_id', 'subject__name'
        ).annotate(average=Avg('value')).order_by('subject__name')
        return Response(averages)
