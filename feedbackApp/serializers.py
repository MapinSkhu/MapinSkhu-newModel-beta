from rest_framework import serializers
from .models import Feedback

class FeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = Feedback
        fields = ['id', 'content', 'created_at']
        read_only_fields = ['created_at'] # 생성 시간은 서버가 정하므로 읽기 전용