from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model
from students.models import StudentProfile

User = get_user_model()

class StudentAuthBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        try:
            user = User.objects.get(username=username, is_student=True)
            if hasattr(user, 'student_profile'):
                profile = user.student_profile
                # Last 4 digits + DOB (DDMMYY)
                reg_last_4 = profile.register_number[-4:] if len(profile.register_number) >= 4 else profile.register_number
                dob_str = profile.dob.strftime('%d%m%y')
                expected_password = f"{reg_last_4}{dob_str}"
                
                if password == expected_password:
                    return user
        except User.DoesNotExist:
            return None
        return None
