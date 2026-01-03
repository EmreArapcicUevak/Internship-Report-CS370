import os
import base64
from django.db import models
from django.core.validators import RegexValidator

# database_interface/models.py
from django.db import models
from django.core.validators import RegexValidator


class CredentialSet(models.Model):
    """
    Stores login credentials securely (passwords will be encrypted with Fernet).
    """
    username = models.CharField(max_length=150)
    password_cipher = models.TextField()   # Fernet-encrypted password
    secret_cipher = models.TextField(blank=True, null=True)  # Fernet-encrypted enable secret

    created_at = models.DateTimeField(auto_now_add=True)


class Switch(models.Model):
    """
    Represents a network switch/device.
    """
    device_name = models.CharField(max_length=100, unique=True)
    ip_address = models.GenericIPAddressField(protocol="both", unpack_ipv4=True)
    mac_address = models.CharField(
        max_length=17,
        blank=True,
        null=True,
        validators=[RegexValidator(regex=r'^([0-9A-Fa-f]{2}:){5}([0-9A-Fa-f]{2})$', message="Invalid MAC address")]
    )
    model = models.CharField(max_length=50, blank=True, null=True)
    location = models.CharField(max_length=100, blank=True, null=True)

    # Link to credentials (store encrypted passwords in CredentialSet)
    credentials = models.ForeignKey(
        CredentialSet,
        on_delete=models.PROTECT,
        related_name="switches"
    )

    last_polled = models.DateTimeField(blank=True, null=True)  # optional monitoring metadata

    class Meta:
        ordering = ["device_name"]

    def __str__(self):
        return f"{self.device_name} ({self.ip_address})"
