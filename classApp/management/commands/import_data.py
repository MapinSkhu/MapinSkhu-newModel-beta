import csv
from django.core.management.base import BaseCommand
from classApp.models import Room, Classes, Kwan 

class Command(BaseCommand):
    help = 'CSV 데이터를 불러와 DB에 저장합니다. (외래키 미사용 버전)'

    def handle(self, *args, **kwargs):
        # 1. Kwan 데이터 입력 (건물/관 정보)
        with open('./static/csv/all_kwan.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                Kwan.objects.update_or_create(
                    kwan_num=row['kwan_num'],
                    defaults={'kwan_name': row['kwan_name']}
                )
        self.stdout.write(self.style.SUCCESS('Kwan 데이터 입력 완료'))

        # 2. Room 데이터 입력
        with open('./static/csv/all_rooms.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                clean_row = {k.strip(): v for k, v in row.items()}
                
                # 1. 공통 필수 필드 먼저 설정
                room_defaults = {
                    'kwan_name': clean_row['kwan_name'],
                    'floor': clean_row['floor'],
                }
                
                # 2. 숫자가 필요한 필드는 값이 있을 때만 추가
                # 이렇게 하면 값이 없는 필드는 딕셔너리에 포함되지 않아 모델의 default가 작동합니다.
                if clean_row.get('chair'):
                    room_defaults['chair'] = clean_row['chair']
                if clean_row.get('power'):
                    room_defaults['power'] = clean_row['power']
                    
                Room.objects.update_or_create(
                    room=clean_row['room'],
                    defaults=room_defaults
                )
        self.stdout.write(self.style.SUCCESS('Room 데이터 입력 완료'))

        # 3. Classes 데이터 입력 (문자열로 직접 저장)
        with open('./static/csv/csv26_1.csv', 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            
            # [중요] 헤더(컬럼명) 자체를 깨끗하게 정리합니다.
            # Numbers에서 생긴 보이지 않는 공백이나 특수문자를 제거합니다.
            reader.fieldnames = [name.strip() for name in reader.fieldnames]

            for row in reader:
                # 데이터 값들도 앞뒤 공백을 제거합니다.
                clean_row = {k: v.strip() for k, v in row.items() if k}

                # 값이 비어있을 때 처리할 필드들 정리
                # 시작/종료 시간이 비어있으면 None(null)으로 처리
                start_time = clean_row.get('start') if clean_row.get('start') else None
                end_time = clean_row.get('end') if clean_row.get('end') else None

                Classes.objects.create(
                    kind=clean_row.get('kind', '기본'), # 'kind'가 없으면 '기본'값 사용
                    code=clean_row.get('code', ''),
                    class_name=clean_row.get('class_name', ''),
                    prof=clean_row.get('prof', ''),
                    room1=clean_row.get('room1', ''),
                    room2=clean_row.get('room2', ''),
                    start=start_time,
                    end=end_time,
                    date1=clean_row.get('date1', ''),
                    date2=clean_row.get('date2', ''),
                    kwan_name=clean_row.get('kwan_name', '')
                )
        self.stdout.write(self.style.SUCCESS('Classes 데이터 입력 완료'))