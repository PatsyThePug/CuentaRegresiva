import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time

class CountdownTimer:
    def __init__(self, root):
        self.root = root
        self.root.title("Temporizador")
        self.root.geometry("400x300")
        self.root.configure(bg='#2c3e50')
        
        # Variables
        self.time_remaining = 0
        self.is_running = False
        self.timer_thread = None
        
        self.setup_ui()
        
    def setup_ui(self):
        # Configurar estilo
        style = ttk.Style()
        style.theme_use('clam')
        
        # Frame principal
        main_frame = tk.Frame(self.root, bg='#2c3e50')
        main_frame.pack(expand=True, fill='both', padx=20, pady=20)
        
        # Título
        title_label = tk.Label(main_frame, text="TEMPORIZADOR", 
                              font=('Arial', 16, 'bold'), 
                              fg='#ecf0f1', bg='#2c3e50')
        title_label.pack(pady=(0, 20))
        
        # Frame para entrada de tiempo
        input_frame = tk.Frame(main_frame, bg='#2c3e50')
        input_frame.pack(pady=10)
        
        # Campos de entrada
        tk.Label(input_frame, text="Minutos:", font=('Arial', 12), 
                fg='#ecf0f1', bg='#2c3e50').grid(row=0, column=0, padx=5)
        self.minutes_entry = tk.Entry(input_frame, font=('Arial', 12), 
                                     width=5, justify='center')
        self.minutes_entry.grid(row=0, column=1, padx=5)
        self.minutes_entry.insert(0, "5")
        
        tk.Label(input_frame, text="Segundos:", font=('Arial', 12), 
                fg='#ecf0f1', bg='#2c3e50').grid(row=0, column=2, padx=5)
        self.seconds_entry = tk.Entry(input_frame, font=('Arial', 12), 
                                     width=5, justify='center')
        self.seconds_entry.grid(row=0, column=3, padx=5)
        self.seconds_entry.insert(0, "0")
        
        # Display del tiempo
        self.time_display = tk.Label(main_frame, text="05:00", 
                                   font=('Arial', 48, 'bold'), 
                                   fg='#3498db', bg='#2c3e50')
        self.time_display.pack(pady=30)
        
        # Frame para botones
        button_frame = tk.Frame(main_frame, bg='#2c3e50')
        button_frame.pack(pady=20)
        
        # Botones
        self.start_button = tk.Button(button_frame, text="INICIAR", 
                                     command=self.start_timer,
                                     font=('Arial', 12, 'bold'),
                                     bg='#27ae60', fg='white',
                                     width=10, height=2,
                                     relief='flat')
        self.start_button.pack(side='left', padx=5)
        
        self.pause_button = tk.Button(button_frame, text="PAUSAR", 
                                     command=self.pause_timer,
                                     font=('Arial', 12, 'bold'),
                                     bg='#f39c12', fg='white',
                                     width=10, height=2,
                                     relief='flat')
        self.pause_button.pack(side='left', padx=5)
        
        self.reset_button = tk.Button(button_frame, text="REINICIAR", 
                                     command=self.reset_timer,
                                     font=('Arial', 12, 'bold'),
                                     bg='#e74c3c', fg='white',
                                     width=10, height=2,
                                     relief='flat')
        self.reset_button.pack(side='left', padx=5)
        
    def start_timer(self):
        if not self.is_running:
            try:
                if self.time_remaining == 0:
                    minutes = int(self.minutes_entry.get() or 0)
                    seconds = int(self.seconds_entry.get() or 0)
                    self.time_remaining = minutes * 60 + seconds
                
                if self.time_remaining > 0:
                    self.is_running = True
                    self.start_button.config(state='disabled')
                    self.timer_thread = threading.Thread(target=self.run_timer)
                    self.timer_thread.daemon = True
                    self.timer_thread.start()
                else:
                    messagebox.showwarning("Advertencia", "Por favor ingresa un tiempo válido")
                    
            except ValueError:
                messagebox.showerror("Error", "Por favor ingresa números válidos")
    
    def pause_timer(self):
        self.is_running = False
        self.start_button.config(state='normal')
    
    def reset_timer(self):
        self.is_running = False
        self.time_remaining = 0
        self.start_button.config(state='normal')
        self.update_display()
    
    def run_timer(self):
        while self.is_running and self.time_remaining > 0:
            self.update_display()
            time.sleep(1)
            self.time_remaining -= 1
        
        if self.time_remaining <= 0 and self.is_running:
            self.timer_finished()
    
    def update_display(self):
        minutes = self.time_remaining // 60
        seconds = self.time_remaining % 60
        time_text = f"{minutes:02d}:{seconds:02d}"
        
        # Cambiar color según el tiempo restante
        if self.time_remaining <= 10:
            color = '#e74c3c'  # Rojo
        elif self.time_remaining <= 60:
            color = '#f39c12'  # Naranja
        else:
            color = '#3498db'  # Azul
            
        self.time_display.config(text=time_text, fg=color)
    
    def timer_finished(self):
        self.is_running = False
        self.start_button.config(state='normal')
        self.time_display.config(fg='#e74c3c')
        messagebox.showinfo("¡Tiempo terminado!", "El temporizador ha llegado a cero")
        
        # Parpadeo visual
        for _ in range(3):
            self.time_display.config(bg='#e74c3c')
            self.root.update()
            time.sleep(0.3)
            self.time_display.config(bg='#2c3e50')
            self.root.update()
            time.sleep(0.3)

def main():
    root = tk.Tk()
    app = CountdownTimer(root)
    
    # Centrar ventana
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    root.mainloop()

if __name__ == "__main__":
    main()