import json
from datetime import datetime
from django.core.management.base import BaseCommand
from classApp.models import Room
from feedbackApp.models import Feedback
from classApp.serializers import ClassroomListSerializer, RoomClassDetailSerializer
from feedbackApp.serializers import FeedbackSerializer

class Command(BaseCommand):
    help = '시리얼라이저 로직을 반영하여 프론트엔드용 정적 JSON을 생성합니다.'

    def handle(self, *args, **kwargs):
        # --- 공통 설정 (현재 시간 기준) ---
        now = datetime.now()
        # 요일 변환 (월, 화, 수, 목, 금, 토, 일 형식으로 맞춤)
        weekdays = ['월', '화', '수', '목', '금', '토', '일']
        current_date = weekdays[now.weekday()] 
        current_time = now.time()

        # 1. 강의실 리스트 JSON (ClassroomListSerializer 사용)
        rooms = Room.objects.all()
        # 시리얼라이저에 context로 시간과 요일을 넘겨줘야 is_available이 계산됩니다.
        list_serializer = ClassroomListSerializer(
            rooms, 
            many=True, 
            context={'search_time': current_time, 'search_date': current_date}
        )
        
        with open('static_classrooms.json', 'w', encoding='utf-8') as f:
            json.dump({"classroom_list": list_serializer.data}, f, ensure_ascii=False, indent=2)
        self.stdout.write(self.style.SUCCESS(f'1. static_classrooms.json 생성 완료 (기준: {current_date}요일 {current_time.strftime("%H:%M")})'))


        # 2. 강의실 상세 정보 JSON (RoomClassDetailSerializer 사용)
        # 모든 강의실에 대해 각각의 수업 시간표가 포함된 상세 데이터를 생성합니다.
        detail_serializer = RoomClassDetailSerializer(rooms, many=True)
        
        with open('static_room_details.json', 'w', encoding='utf-8') as f:
            json.dump(detail_serializer.data, f, ensure_ascii=False, indent=2)
        self.stdout.write(self.style.SUCCESS('2. static_room_details.json 생성 완료 (강의실별 수업 목록 포함)'))
