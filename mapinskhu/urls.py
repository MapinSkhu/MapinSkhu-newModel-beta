"""mapinskhu URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings 
from django.conf.urls.static import static
import classApp.views, feedbackApp.views
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView

urlpatterns = [
    path('skhu21it4/', admin.site.urls),

    # 1. API 스키마 파일 (YAML/JSON) 생성
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    # 2. Swagger UI (가장 많이 쓰는 인터페이스)
    path('api/schema/swagger-ui/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    # 3. Redoc (또 다른 깔끔한 문서 스타일 - 선택 사항)
    # path('api/schema/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),

    path('api/classroom/', classApp.views.ClassroomListView.as_view(), name='classroom'),
    path('api/classroom/<int:room_id>/', classApp.views.RoomDetailView.as_view(), name='room-detail'),
    path('api/feedback/', feedbackApp.views.FeedbackCreateView.as_view(), name='feedback-create'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
