# database_interface/views.py
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from .models import Switch, CredentialSet
from .serializers import SwitchSerializer
from cryptography.fernet import Fernet
from dotenv import load_dotenv
from cryptography.fernet import Fernet
import os 

load_dotenv()

fernet_key = os.getenv("FERNET_KEY")
fernet_key_bytes = fernet_key.encode()
fernet = Fernet(fernet_key_bytes)

@api_view(['GET'])
def switch_list(request):
    switches = Switch.objects.all()
    serializer = SwitchSerializer(switches, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def create_switch(request):
    data = request.data

    # Encrypt password & secret
    encrypted_password = fernet.encrypt(data['password'].encode())
    encrypted_secret = fernet.encrypt(data['secret'].encode()) if data.get('secret') else None

    # Create a CredentialSet object
    credentials = CredentialSet.objects.create(
        username=data['username'],
        password_cipher=encrypted_password,
        secret_cipher=encrypted_secret
    )

    # Create the Switch object
    switch = Switch.objects.create(
        device_name=data['device_name'],
        ip_address=data['ip_address'],
        mac_address=data.get('mac_address'),
        model=data.get('model'),
        location=data.get('location'),
        credentials=credentials
    )

    return Response({
        "id": switch.id,
        "device_name": switch.device_name,
        "ip_address": switch.ip_address
    }, status=status.HTTP_201_CREATED)