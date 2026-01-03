from rest_framework import serializers
from .models import Switch, CredentialSet
from cryptography.fernet import Fernet
from dotenv import load_dotenv
import os

class SwitchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Switch
        fields = ['device_name', 'ip_address', 'model', 'location', 'last_polled']