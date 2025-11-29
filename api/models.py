from django.db import models
from django.utils import timezone

# 1. Modelo Departamento (Requisito Pauta: Departamentos o zonas)
class Departamento(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre

# 2. Modelo Usuario
class Usuario(models.Model):
    # Opciones requeridas por Pauta (Roles: Admin, Operador)
    ROLES = [
        ('ADMIN', 'Admin'),
        ('OPERADOR', 'Operador'),
    ]
    ESTADOS = [
        ('ACTIVO', 'Activo'),
        ('INACTIVO', 'Inactivo'),
        ('BLOQUEADO', 'Bloqueado'),
    ]

    idUsu = models.AutoField(primary_key=True)
    
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100, blank=True, null=True)
    usuario = models.CharField(max_length=50, unique=True, blank=True, null=True)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    rut = models.CharField(max_length=12, blank=True, null=True)
    
    rol = models.CharField(max_length=10, choices=ROLES, default='OPERADOR')
    estado = models.CharField(max_length=10, choices=ESTADOS, default='ACTIVO')
    
    departamento = models.ForeignKey(Departamento, on_delete=models.SET_NULL, null=True, blank=True, related_name='usuarios')

    def __str__(self):
        return f"{self.nombre} {self.apellido or ''}"

# 3. Modelo Sensor
class Sensor(models.Model):
    ESTADOS_SENSOR = [
        ('ACTIVO', 'Activo'),
        ('INACTIVO', 'Inactivo'),
        ('PERDIDO', 'Perdido'),
    ]

    idSensor = models.AutoField(primary_key=True)
    
    # Requisito Pauta: Código único (UID/MAC)
    codigoSensor = models.CharField(max_length=50, unique=True, help_text="UID de tarjeta o MAC") 
    
    estado = models.CharField(max_length=10, choices=ESTADOS_SENSOR, default='INACTIVO')
    
    # Relación con Usuario Dueño
    usuario_dueno = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='sensores')
    
    # Relación con Departamento
    departamento = models.ForeignKey(Departamento, on_delete=models.SET_NULL, null=True, blank=True)

    fechaAlta = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.codigoSensor} ({self.estado})"

# 4. Modelo Historial/Evento
class Historial(models.Model):
    TIPOS_EVENTO = [
        ('RFID', 'Lectura RFID'),
        ('APERTURA_MANUAL', 'Apertura Manual'),
    ]
    RESULTADOS = [
        ('PERMITIDO', 'Acceso Permitido'),
        ('DENEGADO', 'Acceso Denegado'),
    ]

    sensor = models.ForeignKey(Sensor, on_delete=models.CASCADE, null=True, blank=True)
    
    fechaHora = models.DateTimeField(default=timezone.now)
    tipoEvento = models.CharField(max_length=20, choices=TIPOS_EVENTO)
    resultado = models.CharField(max_length=20, choices=RESULTADOS)
    
    nombreUsuario = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return f"{self.tipoEvento} - {self.resultado} - {self.fechaHora}"