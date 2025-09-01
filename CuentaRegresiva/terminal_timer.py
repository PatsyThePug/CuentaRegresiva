import time
import os
import sys
import threading
from datetime import datetime

class TerminalTimer:
    def __init__(self):
        self.time_remaining = 0
        self.is_running = False
        self.is_paused = False
        
    def clear_screen(self):
        os.system('clear' if os.name == 'posix' else 'cls')
    
    def get_time_input(self):
        """Obtener tiempo del usuario"""
        print("\n" + "="*50)
        print("🕐 TEMPORIZADOR DE CUENTA REGRESIVA 🕐".center(50))
        print("="*50)
        
        while True:
            try:
                minutes = input("\n⏰ Ingresa los minutos (predeterminado 5): ").strip()
                minutes = int(minutes) if minutes else 5
                
                seconds = input("⏰ Ingresa los segundos (predeterminado 0): ").strip()
                seconds = int(seconds) if seconds else 0
                
                if minutes < 0 or seconds < 0:
                    print("❌ Por favor ingresa números positivos")
                    continue
                    
                if seconds >= 60:
                    minutes += seconds // 60
                    seconds = seconds % 60
                
                self.time_remaining = minutes * 60 + seconds
                
                if self.time_remaining == 0:
                    print("❌ Por favor ingresa un tiempo mayor a 0")
                    continue
                    
                return minutes, seconds
                
            except ValueError:
                print("❌ Por favor ingresa números válidos")
    
    def format_time(self, total_seconds):
        """Formatear tiempo en MM:SS"""
        minutes = total_seconds // 60
        seconds = total_seconds % 60
        return f"{minutes:02d}:{seconds:02d}"
    
    def get_color(self, remaining):
        """Obtener color según tiempo restante"""
        if remaining <= 10:
            return "🔴"  # Rojo para últimos 10 segundos
        elif remaining <= 60:
            return "🟠"  # Naranja para último minuto
        else:
            return "🔵"  # Azul para más de 1 minuto
    
    def display_timer(self):
        """Mostrar el temporizador en pantalla"""
        self.clear_screen()
        
        color_indicator = self.get_color(self.time_remaining)
        time_str = self.format_time(self.time_remaining)
        
        print("\n" + "="*60)
        print("🕐 TEMPORIZADOR DE CUENTA REGRESIVA 🕐".center(60))
        print("="*60)
        print()
        
        # Display principal del tiempo
        print("┌" + "─"*25 + "┐")
        print("│" + f"  {color_indicator} {time_str} {color_indicator}  ".center(25) + "│")
        print("└" + "─"*25 + "┘")
        print()
        
        # Barra de progreso visual
        if hasattr(self, 'initial_time') and self.initial_time > 0:
            progress = (self.initial_time - self.time_remaining) / self.initial_time
            bar_length = 40
            filled = int(progress * bar_length)
            bar = "█" * filled + "░" * (bar_length - filled)
            print(f"Progreso: [{bar}] {progress*100:.1f}%")
            print()
        
        # Estado actual
        if self.is_running and not self.is_paused:
            status = "🟢 EJECUTÁNDOSE"
        elif self.is_paused:
            status = "🟡 PAUSADO"
        else:
            status = "⚪ DETENIDO"
            
        print(f"Estado: {status}")
        print()
        
        # Controles disponibles
        if not self.is_running or self.is_paused:
            print("Controles: [ENTER] Iniciar/Reanudar | [p] Pausar | [r] Reiniciar | [q] Salir")
        else:
            print("Controles: [p] Pausar | [r] Reiniciar | [q] Salir")
    
    def run_countdown(self):
        """Ejecutar la cuenta regresiva"""
        while self.is_running and self.time_remaining > 0:
            if not self.is_paused:
                self.display_timer()
                time.sleep(1)
                self.time_remaining -= 1
            else:
                time.sleep(0.1)  # Pausa corta cuando está pausado
        
        if self.time_remaining <= 0 and self.is_running:
            self.timer_finished()
    
    def timer_finished(self):
        """Manejar cuando el temporizador termina"""
        self.is_running = False
        
        # Animación de finalización
        for i in range(5):
            self.clear_screen()
            print("\n" + "="*60)
            if i % 2 == 0:
                print("🎉 ¡TIEMPO TERMINADO! 🎉".center(60))
                print("🔥 00:00 🔥".center(60))
            else:
                print("🎊 ¡TIEMPO TERMINADO! 🎊".center(60))
                print("💥 00:00 💥".center(60))
            print("="*60)
            time.sleep(0.5)
        
        input("\nPresiona ENTER para continuar...")
    
    def handle_input(self):
        """Manejar entrada del usuario durante la ejecución"""
        while self.is_running:
            try:
                user_input = input().strip().lower()
                
                if user_input == 'p':
                    self.is_paused = not self.is_paused
                elif user_input == 'r':
                    self.reset_timer()
                elif user_input == 'q':
                    self.is_running = False
                    break
                    
            except EOFError:
                break
            except KeyboardInterrupt:
                self.is_running = False
                break
    
    def reset_timer(self):
        """Reiniciar el temporizador"""
        self.is_running = False
        self.is_paused = False
        
    def start(self):
        """Función principal para iniciar el temporizador"""
        while True:
            try:
                minutes, seconds = self.get_time_input()
                self.initial_time = self.time_remaining
                
                print(f"\n✅ Temporizador configurado: {self.format_time(self.time_remaining)}")
                input("Presiona ENTER para iniciar...")
                
                self.is_running = True
                self.is_paused = False
                
                # Crear hilos para el temporizador y manejo de entrada
                timer_thread = threading.Thread(target=self.run_countdown)
                input_thread = threading.Thread(target=self.handle_input)
                
                timer_thread.daemon = True
                input_thread.daemon = True
                
                timer_thread.start()
                input_thread.start()
                
                # Esperar a que termine el temporizador
                timer_thread.join()
                
                # Preguntar si quiere otro temporizador
                self.clear_screen()
                continue_timer = input("\n¿Quieres configurar otro temporizador? (s/n): ").strip().lower()
                if continue_timer != 's' and continue_timer != 'si':
                    break
                    
            except KeyboardInterrupt:
                print("\n\n👋 ¡Hasta luego!")
                break

def main():
    timer = TerminalTimer()
    timer.start()

if __name__ == "__main__":
    main()