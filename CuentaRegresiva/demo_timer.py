import time
import os

def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')

def format_time(total_seconds):
    """Formatear tiempo en MM:SS"""
    minutes = total_seconds // 60
    seconds = total_seconds % 60
    return f"{minutes:02d}:{seconds:02d}"

def get_color_indicator(remaining):
    """Obtener indicador de color según tiempo restante"""
    if remaining <= 10:
        return "🔴"  # Rojo para últimos 10 segundos
    elif remaining <= 60:
        return "🟠"  # Naranja para último minuto
    else:
        return "🔵"  # Azul para más de 1 minuto

def display_timer(time_remaining, initial_time):
    """Mostrar el temporizador en pantalla"""
    clear_screen()
    
    color_indicator = get_color_indicator(time_remaining)
    time_str = format_time(time_remaining)
    
    print("\n" + "="*60)
    print("🕐 TEMPORIZADOR DE CUENTA REGRESIVA 🕐".center(60))
    print("="*60)
    print()
    
    # Display principal del tiempo
    print("┌" + "─"*30 + "┐")
    print("│" + f"   {color_indicator} {time_str} {color_indicator}   ".center(30) + "│")
    print("└" + "─"*30 + "┘")
    print()
    
    # Barra de progreso visual
    if initial_time > 0:
        progress = (initial_time - time_remaining) / initial_time
        bar_length = 40
        filled = int(progress * bar_length)
        bar = "█" * filled + "░" * (bar_length - filled)
        print(f"Progreso: [{bar}] {progress*100:.1f}%")
        print()
    
    # Estado y información
    print("🟢 EJECUTÁNDOSE...")
    print(f"Tiempo inicial: {format_time(initial_time)}")
    print(f"Tiempo restante: {format_time(time_remaining)}")

def timer_finished():
    """Manejar cuando el temporizador termina"""
    # Animación de finalización
    for i in range(5):
        clear_screen()
        print("\n" + "="*60)
        if i % 2 == 0:
            print("🎉 ¡TIEMPO TERMINADO! 🎉".center(60))
            print("🔥 00:00 🔥".center(60))
        else:
            print("🎊 ¡TIEMPO TERMINADO! 🎊".center(60))
            print("💥 00:00 💥".center(60))
        print("="*60)
        print()
        print("✨ El temporizador ha llegado a cero ✨".center(60))
        time.sleep(0.5)
    
    print("\n🎯 ¡Demostración completada exitosamente!")

def main():
    """Demostración del temporizador con 15 segundos"""
    print("🚀 Iniciando demostración del temporizador...")
    print("⏰ Configurando: 15 segundos")
    time.sleep(2)
    
    # Configurar temporizador de demostración
    initial_time = 15
    time_remaining = initial_time
    
    # Ejecutar cuenta regresiva
    while time_remaining > 0:
        display_timer(time_remaining, initial_time)
        time.sleep(1)
        time_remaining -= 1
    
    # Mostrar finalización
    timer_finished()
    
    print("\n📋 CARACTERÍSTICAS DEL TEMPORIZADOR:")
    print("   ✓ Interfaz visual minimalista")
    print("   ✓ Cambio de colores por tiempo restante")
    print("   ✓ Barra de progreso")
    print("   ✓ Animación al finalizar")
    print("   ✓ Formato MM:SS")
    print("\n💡 Para usar interactivamente, ejecuta: python terminal_timer.py")

if __name__ == "__main__":
    main()