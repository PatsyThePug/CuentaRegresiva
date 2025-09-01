print("🕐 TEMPORIZADOR SIMPLE 🕐")
print("=" * 30)

import time

# Configurar 5 segundos de demostración
tiempo = 5

print(f"\nIniciando cuenta regresiva de {tiempo} segundos...")
time.sleep(1)

# Cuenta regresiva
for i in range(tiempo, 0, -1):
    print(f"⏰ {i} segundos restantes")
    time.sleep(1)

print("\n🎉 ¡TIEMPO TERMINADO! 🎉")
print("✅ El temporizador funcionó correctamente")