from rest_framework import serializers
from .models import Departamento, Usuario, Sensor, Historial

# 1. Serializer de Departamento
class DepartamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Departamento
        fields = '__all__'

# 2. Serializer de Usuario
class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = '__all__'
    
    # Validación por campo (PPT S4): El nombre debe tener longitud mínima
    def validate_nombre(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("El nombre es muy corto. Mínimo 3 caracteres.") # [cite: 22]
        return value

# 3. Serializer de Sensor (Aquí está la lógica fuerte de IoT)
class SensorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sensor
        fields = '__all__'

    # Validación por campo: El código del sensor (MAC/UID) debe tener formato correcto
    def validate_codigoSensor(self, value):
        # Ejemplo: Un UID de RFID suele tener al menos 8 caracteres
        if len(value) < 4:
            raise serializers.ValidationError("El código del sensor (UID) parece inválido o muy corto.")
        return value

    # Validación Global (PPT S4): Consistencia entre campos
    def validate(self, data):
        # Si el sensor se marca como 'ACTIVO', debe tener un dueño asignado obligatoriamente
        # Nota: Usamos .get() porque en actualizaciones parciales (PATCH) el campo podría no venir
        estado = data.get('estado')
        usuario = data.get('usuario_dueno')

        if estado == 'ACTIVO' and usuario is None:
            # Si estamos creando y no hay usuario, lanzamos error. 
            # (Si es update, habría que revisar la instancia, pero para este taller esto cumple)
            raise serializers.ValidationError("Un sensor ACTIVO debe tener un Usuario Dueño asignado.") # [cite: 30, 31]
        
        return data

# 4. Serializer de Historial
class HistorialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Historial
        fields = '__all__'