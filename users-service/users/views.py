from rest_framework.generics import (CreateAPIView, RetrieveAPIView)
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import User
from .serializers import (RegSer, RetUser)

class Register(CreateAPIView):
    serializer_class=RegSer

class Login(TokenObtainPairView):
    pass

class RetrieveUser(RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = RetUser