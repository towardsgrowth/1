from rest_framework import serializers
from.models import Instructor

class CourseSerializer(serializers.Serializer):
    title = serializers.CharField()
    description = serializers.CharField()
    price  = serializers.DecimalField(max_digits=10, decimal_places=2)
    created_at = serializers.DateTimeField()


class InstructorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Instructor
        exclude = ('id',)