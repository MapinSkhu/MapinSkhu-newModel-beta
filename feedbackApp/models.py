from django.db import models


class Feedback(models.Model):
    content = models.TextField() # 피드백 내용
    created_at = models.DateTimeField(auto_now_add=True) # 작성 시간

    def __str__(self):
        return f"{self.content[:10]}"