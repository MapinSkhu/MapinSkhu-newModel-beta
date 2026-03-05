from rest_framework import serializers
from .models import Classes, Room
from datetime import datetime
from django.db import models

# 1. 수업 정보만 담을 간단한 시리얼라이저
class ClassInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Classes
        fields = ['id', 'prof', 'class_name', 'start', 'end', 'date1', 'room1']

# 2. 특정 강의실의 디테일 정보 및 강의시간표 시리얼라이저 (Room 정보 + 해당 장소의 수업들)
class RoomClassDetailSerializer(serializers.ModelSerializer):
    # 해당 강의실에서 진행되는 수업 목록을 담을 커스텀 필드
    classes_in_room = serializers.SerializerMethodField()

    class Meta:
        model = Room
        # 프론트가 요청한 chair, power와 함께 수업 목록을 포함
        fields = ['id', 'room', 'chair', 'power', 'classes_in_room']

    def get_classes_in_room(self, obj):
        # obj는 Room 객체입니다.
        # Room의 room 이름과 Classes의 room1이 일치하는 데이터들을 필터링합니다.
        target_classes = Classes.objects.filter(room1=obj.room)
        # 위에서 만든 시리얼라이저로 데이터를 직렬화합니다 (여러 개이므로 many=True)
        return ClassInfoSerializer(target_classes, many=True).data
    
# 3. 관페이지에 보일 강의실 리스트 시리얼라이저 (빈 강의실 여부 포함)
class ClassroomListSerializer(serializers.ModelSerializer):
    classroom_number = serializers.CharField(source='room')
    is_available = serializers.SerializerMethodField()
    image_url = serializers.ImageField(source='room_image')

    class Meta:
        model = Room
        fields = ['id', 'floor', 'classroom_number', 'is_available', 'image_url']

    def get_is_available(self, obj):
        # View에서 넘겨받은 기준 시간(search_time)을 사용합니다.
        search_time = self.context.get('search_time', datetime.now().time())
        search_date = self.context.get('search_date') # 요일 (예: '월')

        # 해당 강의실(room)에서 현재 요일/시간에 진행 중인 수업이 있는지 확인
        # 외래키가 없으므로 문자열로 직접 비교합니다.
        is_busy = Classes.objects.filter(
            models.Q(room1=obj.room) | models.Q(room2=obj.room), # 해당 강의실에서
            date1=search_date,                                   # 해당 요일에
            start__lte=search_time,                              # 시작시간 <= 현재
            end__gte=search_time                                 # 종료시간 >= 현재
        ).exists()

        return not is_busy # 수업이 없으면 True(사용 가능)