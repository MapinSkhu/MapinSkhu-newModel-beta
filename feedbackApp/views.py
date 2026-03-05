from rest_framework.generics import CreateAPIView
from .models import Feedback
from .serializers import FeedbackSerializer

# 데이터를 생성(Create)만 하는 전용 뷰를 사용하면 코드가 매우 짧아집니다.
class FeedbackCreateView(CreateAPIView):
    queryset = Feedback.objects.all()
    serializer_class = FeedbackSerializer