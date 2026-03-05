from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Room, Classes
from .serializers import RoomClassDetailSerializer, ClassroomListSerializer
from django.utils import timezone
from datetime import datetime

class RoomDetailView(APIView):
    def get(self, request, room_id):
        try:
            # 1. 프론트가 보낸 ID로 해당 강의실을 찾습니다.
            room = Room.objects.get(id=room_id)
            
            # 2. 시리얼라이저를 통해 Room 정보와 수업 정보를 합칩니다.
            serializer = RoomClassDetailSerializer(room)
            
            # 3. 최종 JSON 응답
            return Response(serializer.data, status=status.HTTP_200_OK)
            
        except Room.DoesNotExist:
            return Response({"error": "해당 강의실을 찾을 수 없습니다."}, status=status.HTTP_404_NOT_FOUND)
        
class ClassroomListView(APIView):
    def get(self, request):
        # 1. 프론트엔드 요청 데이터 가져오기 (Query Parameter 기준)
        building_name = request.query_params.get('building_name')
        floor = request.query_params.get('floor')
        is_empty_only = request.query_params.get('isEmptyRoom') == 'true'
        
        # 시간 처리 (프론트가 보낸 ISO 시간 형식을 파이썬 시간 객체로 변환)
        time_str = request.query_params.get('time')
        if time_str:
            dt = datetime.fromisoformat(time_str.replace('Z', '+00:00'))
            search_time = dt.time()
            # 요일 구하기 (0:월, 1:화 ... -> 한국어 요일 매핑 필요)
            weekday_map = ['월', '화', '수', '목', '금', '토', '일']
            search_date = weekday_map[dt.weekday()]
        else:
            search_time = timezone.now().time()
            search_date = '월' # 기본값

        # 2. Room 모델 기본 필터링 (건물, 층)
        rooms = Room.objects.filter(kwan_name=building_name, floor=floor)

        # 3. 빈 강의실만 보기 필터링 (복잡한 로직)
        if is_empty_only:
            # 현재 시간에 수업이 있는 강의실 이름 리스트 추출
            busy_room_names = Classes.objects.filter(
                date1=search_date,
                start__lte=search_time,
                end__gte=search_time
            ).values_list('room1', 'room2')
            
            # 리스트 평탄화 (room1, room2 합치기)
            flat_busy_rooms = set([name for sublist in busy_room_names for name in sublist if name])
            
            # 수업 중인 강의실을 제외한 Room만 필터링
            rooms = rooms.exclude(room__in=flat_busy_rooms)

        # 4. 시리얼라이저 실행 (context로 시간 정보 전달)
        serializer = ClassroomListSerializer(
            rooms, 
            many=True, 
            context={'search_time': search_time, 'search_date': search_date}
        )

        return Response({"classroom_list": serializer.data})