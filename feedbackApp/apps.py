from django.apps import AppConfig

class FeedbackappConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField' # PK(ID) 생성 방식 설정
    name = 'feedbackApp' # 앱의 실제 경로 (폴더 이름)
    verbose_name = '피드백 관리' # 관리자 페이지 등에 표시될 한글 이름 (선택 사항)