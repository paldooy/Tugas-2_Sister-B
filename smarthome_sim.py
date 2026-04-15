import tkinter as tk
from tkinter import ttk
import time

class SmartHomeSim:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulasi Model Komunikasi Terdistribusi - Smart Home")
        self.root.geometry("1100x600")
        
        # --- Variabel Status ---
        self.current_temp = tk.IntVar(value=24)
        self.ac_status = False # False = OFF, True = ON
        
        self.rr_msg_count = 0
        self.pubsub_msg_count = 0
        
        # --- Pengaturan Layout (UI) ---
        self.setup_ui()
        self.draw_network()
        
    def setup_ui(self):
        # Layout Utama (Sisi Kiri dan Kanan)
        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        left_frame = tk.Frame(main_frame)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        right_frame = tk.LabelFrame(main_frame, text="Terminal Output & Metrik")
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        # --- KIRI ATAS: Area Representasi Visual (Canvas UI) ---
        self.canvas = tk.Canvas(left_frame, width=650, height=400, bg="#ffffff", highlightthickness=1, highlightbackground="#ccc")
        self.canvas.pack(pady=(0, 10))
        
        # --- KIRI BAWAH: Panel Kontrol Interaksi Pengguna (Tombol) ---
        control_frame = tk.Frame(left_frame)
        control_frame.pack(fill=tk.BOTH, expand=True)
        
        # Kontrol Komunikasi Request-Response (R-R)
        rr_frame = tk.LabelFrame(control_frame, text="Mode Request-Response (Client-Server / Sinkron)")
        rr_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        self.btn_rr = ttk.Button(rr_frame, text="Aplikasi: Minta Data Suhu Saat Ini", command=self.trigger_rr)
        self.btn_rr.pack(pady=(20, 5))
        ttk.Label(rr_frame, text="(Mengunci UI sampai \nrespons diterima)", font=("Arial", 8, "italic"), justify=tk.CENTER).pack()
        
        # Kontrol Komunikasi Publish-Subscribe (Pub-Sub)
        ps_frame = tk.LabelFrame(control_frame, text="Mode Publish-Subscribe (Event-Driven / Asinkron)")
        ps_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        ttk.Label(ps_frame, text="Simulasi Ubah Suhu Lingkungan:").pack(pady=(10, 0))
        self.temp_slider = ttk.Scale(ps_frame, from_=15, to=35, orient=tk.HORIZONTAL, variable=self.current_temp, command=self.trigger_pubsub)
        self.temp_slider.pack(fill=tk.X, padx=15, pady=5)
        self.lbl_temp_val = ttk.Label(ps_frame, text="24 °C", font=("Arial", 11, "bold"))
        self.lbl_temp_val.pack()
        
        # --- KANAN: Panel Metrik & Terminal Log ---
        # Panel Metrik
        self.lbl_rr_metric = ttk.Label(right_frame, text="Total Pesan R-R: 0 | Latensi: - ms", foreground="blue", font=("Arial", 10, "bold"))
        self.lbl_rr_metric.pack(anchor=tk.W, padx=10, pady=(10, 2))
        
        self.lbl_ps_metric = ttk.Label(right_frame, text="Total Pesan Pub-Sub: 0 | Latensi: - ms", foreground="green", font=("Arial", 10, "bold"))
        self.lbl_ps_metric.pack(anchor=tk.W, padx=10, pady=2)
        
        ttk.Separator(right_frame, orient=tk.HORIZONTAL).pack(fill=tk.X, padx=5, pady=10)
        
        # Terminal Hitam (Log Box)
        self.log_text = tk.Text(right_frame, width=45, state=tk.DISABLED, font=("Consolas", 10), bg="#1e1e1e", fg="#00ff00", wrap=tk.WORD)
        self.log_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.log("Sistem dimulai.\nMenunggu interaksi Anda...\n")

    def log(self, message):
        """Fungsi utilitas untuk mencetak ke area log"""
        self.log_text.config(state=tk.NORMAL)
        self.log_text.insert(tk.END, f"[{time.strftime('%H:%M:%S')}] {message}\n")
        self.log_text.see(tk.END)
        self.log_text.config(state=tk.DISABLED)

    def draw_network(self):
        """Menggambar komponen sistem terdistribusi (Node) pada Canvas"""
        # Koordinat Posisi Node disesuaikan dengan dimensi Canvas baru (650x400)
        self.coords = {
            "SENSOR": (110, 90),
            "AC": (540, 90),
            "HUB": (325, 180),
            "APP": (325, 310)
        }
        
        # Menggambar garis koneksi jaringan
        self.canvas.create_line(self.coords["SENSOR"], self.coords["HUB"], dash=(4, 4), fill="gray")
        self.canvas.create_line(self.coords["AC"], self.coords["HUB"], dash=(4, 4), fill="gray")
        self.canvas.create_line(self.coords["APP"], self.coords["HUB"], dash=(4, 4), fill="gray")
        
        # Menginisialisasi visual objek Node
        self.nodes = {}
        self.nodes["SENSOR"] = self.create_node(self.coords["SENSOR"], "Node Sensor Suhu", "lightblue", "SENSOR")
        self.nodes["AC"] = self.create_node(self.coords["AC"], "Node Mesin AC\n(Status: MATI)", "lightcoral", "AC")
        self.nodes["HUB"] = self.create_node(self.coords["HUB"], "Smart Hub Server\n(Message Broker)", "orange", "HUB")
        self.nodes["APP"] = self.create_node(self.coords["APP"], "Aplikasi Pengguna", "lightgreen", "APP")

    def create_node(self, pos, text, color, node_type=""):
        """Membuat bentuk ikon dan label untuk setiap node"""
        x, y = pos
        
        if node_type == "APP":
            # Handphone (Smartphone)
            bg = self.canvas.create_rectangle(x-25, y-45, x+25, y+45, fill=color, outline="#333", width=2)
            self.canvas.create_rectangle(x-20, y-35, x+20, y+30, fill="#fff", outline="#ccc") # Layar
            self.canvas.create_oval(x-5, y+35, x+5, y+40, fill="#555") # Tombol Home
            self.canvas.create_line(x-10, y-40, x+10, y-40, width=2, fill="#555") # Speaker atas
            label = self.canvas.create_text(x, y-65, text=text, font=("Arial", 9, "bold"), justify=tk.CENTER)
            
        elif node_type == "HUB":
            # Router / Smart Hub
            self.canvas.create_line(x-20, y-20, x-25, y-40, width=3, fill="#333") # Antena Kiri
            self.canvas.create_line(x+20, y-20, x+25, y-40, width=3, fill="#333") # Antena Kanan
            bg = self.canvas.create_rectangle(x-40, y-20, x+40, y+20, fill=color, outline="#333", width=2)
            self.canvas.create_oval(x-20, y-5, x-10, y+5, fill="#0f0", outline="#050") # Lampu indikator 1
            self.canvas.create_oval(x, y-5, x+10, y+5, fill="#0f0", outline="#050") # Lampu indikator 2
            label = self.canvas.create_text(x, y-55, text=text, font=("Arial", 9, "bold"), justify=tk.CENTER)
            
        elif node_type == "AC":
            # Mesin AC (Air Conditioner)
            bg = self.canvas.create_rectangle(x-50, y-20, x+50, y+20, fill=color, outline="#333", width=3)
            self.canvas.create_line(x-40, y+5, x+40, y+5, width=1, fill="#666") # Ventilasi 1
            self.canvas.create_line(x-40, y+10, x+40, y+10, width=1, fill="#666") # Ventilasi 2
            self.canvas.create_line(x-40, y+15, x+40, y+15, width=1, fill="#666") # Ventilasi 3
            self.ac_led = self.canvas.create_oval(x+35, y-10, x+43, y-2, fill="red") # Lampu Status AC
            label = self.canvas.create_text(x, y-45, text=text, font=("Arial", 9, "bold"), justify=tk.CENTER)
            
        elif node_type == "SENSOR":
            # Thermostat / Sensor Suhu
            bg = self.canvas.create_rectangle(x-15, y-30, x+15, y+30, fill=color, outline="#333", width=2)
            self.canvas.create_oval(x-8, y+10, x+8, y+26, fill="red", outline="#800") # Bohlam termometer
            self.canvas.create_line(x, y+10, x, y-20, fill="red", width=4) # Pipa air raksa
            self.canvas.create_line(x-5, y-10, x, y-10, fill="black") # Skala
            self.canvas.create_line(x-5, y, x, y, fill="black")       # Skala
            label = self.canvas.create_text(x, y-50, text=text, font=("Arial", 9, "bold"), justify=tk.CENTER)

        else:
            # Fallback (Bentuk Oval Default)
            r = 45
            bg = self.canvas.create_oval(x-r, y-r, x+r, y+r, fill=color, outline="black", width=2)
            label = self.canvas.create_text(x, y, text=text, font=("Arial", 9, "bold"), justify=tk.CENTER)
            
        return {"bg": bg, "label": label}

    def update_node_text(self, node_name, new_text):
        """Memperbarui teks yang berada di dalam node visual"""
        self.canvas.itemconfig(self.nodes[node_name]["label"], text=new_text)
        
    def update_ac_visual(self, is_on):
        """Mengubah warna dan status visual AC saat menerima perintah"""
        color = "cyan" if is_on else "lightcoral"
        status = "MENYALA" if is_on else "MATI"
        led_color = "#0f0" if is_on else "red"
        
        self.canvas.itemconfig(self.nodes["AC"]["bg"], fill=color)
        self.canvas.itemconfig(self.ac_led, fill=led_color)
        self.update_node_text("AC", f"Node Mesin AC\n(Status: {status})")

    def animate_packet(self, start_node, end_node, color, callback=None):
        """Animasi representasi pengiriman data antar node (Simulasi jaringan)"""
        x1, y1 = self.coords[start_node]
        x2, y2 = self.coords[end_node]
        
        r = 6
        packet = self.canvas.create_oval(x1-r, y1-r, x1+r, y1+r, fill=color, outline="black")
        
        steps = 20
        duration_ms = 500 # Waktu latensi simulasi per link (0.5 detik)
        step_duration = duration_ms // steps
        
        dx = (x2 - x1) / steps
        dy = (y2 - y1) / steps
        
        def move(count):
            if count < steps:
                self.canvas.move(packet, dx, dy)
                self.root.after(step_duration, move, count + 1)
            else:
                self.canvas.delete(packet)
                if callback:
                    callback() # Lanjutkan ke tahap logika berikutnya
                    
        move(0)

    # ---------------------------------------------------------
    # IMPLEMENTASI LOGIKA INTERAKSI 1: REQUEST - RESPONSE
    # ---------------------------------------------------------
    def trigger_rr(self):
        """Dieksekusi ketika pengguna menekan tombol Request dari Aplikasi"""
        self.btn_rr.config(state=tk.DISABLED) # Memblokir UI, ciri khas proses sinkron (blocking)
        start_time = time.time()
        self.log("R-R: Aplikasi mengirim Request data ke Hub...")
        
        # Tahap 1: App -> Hub
        def step1_done():
            self.rr_msg_count += 1
            self.log("R-R: Hub meneruskan Request ke Sensor Suhu...")
            self.animate_packet("HUB", "SENSOR", "blue", step2_done)
            
        # Tahap 2: Hub -> Sensor
        def step2_done():
            self.rr_msg_count += 1
            temp = self.current_temp.get()
            self.log(f"R-R: Sensor membaca suhu lingkungan ({temp}°C) & mengirim Response...")
            self.animate_packet("SENSOR", "HUB", "blue", step3_done)
            
        # Tahap 3: Sensor -> Hub
        def step3_done():
            self.rr_msg_count += 1
            self.log("R-R: Hub menerima Response dan mendistribusikan kembali ke Aplikasi...")
            self.animate_packet("HUB", "APP", "blue", step4_done)
            
        # Tahap 4: Hub -> App
        def step4_done():
            self.rr_msg_count += 1
            temp = self.current_temp.get()
            latency = int((time.time() - start_time) * 1000)
            
            self.update_node_text("APP", f"Aplikasi Pengguna\n(Suhu: {temp}°C)")
            self.lbl_rr_metric.config(text=f"Total Pesan R-R: {self.rr_msg_count} | Latensi Terakhir: {latency} ms")
            self.log(f"R-R Selesai. Latensi Total: {latency}ms. (UI Dibuka Kembali)")
            
            self.btn_rr.config(state=tk.NORMAL) # Membuka blokir UI
            
        # Memulai rantai dengan mengirim pesan dari APP ke HUB
        self.animate_packet("APP", "HUB", "blue", step1_done)


    # ---------------------------------------------------------
    # IMPLEMENTASI LOGIKA INTERAKSI 2: PUBLISH - SUBSCRIBE
    # ---------------------------------------------------------
    def trigger_pubsub(self, event=None):
        """Dieksekusi setiap kali slider suhu digeser, mensimulasikan perubahan suhu alam"""
        temp = self.current_temp.get()
        self.lbl_temp_val.config(text=f"{temp} °C")
        self.update_node_text("SENSOR", f"Node Sensor Suhu\n({temp}°C)")
        
        # Mekanisme debouncing: mencegah banjir event (spam) jika slider digeser lambat
        if hasattr(self, '_ps_timer'):
            self.root.after_cancel(self._ps_timer)
        self._ps_timer = self.root.after(400, self._execute_pubsub)
        
    def _execute_pubsub(self):
        """Logika Pub-Sub yang sebenarnya dieksekusi"""
        start_time = time.time()
        temp = self.current_temp.get()
        self.log(f"PubSub: EVENT BARU! Suhu menjadi {temp}°C. Sensor melakukan Publish data ke Broker Topic...")
        
        # Tahap 1: Sensor -> Hub (Publish)
        def step1_done():
            self.pubsub_msg_count += 1
            self.log("PubSub: Broker Hub mendistribusikan Notifikasi ke semua Subscriber (AC & Aplikasi) secara paralel...")
            
            # Hub mendistribusikan ke AC dan App secara PARALEL (Asinkron tanpa memblokir)
            self.animate_packet("HUB", "AC", "green", lambda: step2_done("AC"))
            self.animate_packet("HUB", "APP", "green", lambda: step2_done("APP"))
            
        # Penampung respons paralel
        counter = {"done": 0}
        def step2_done(target):
            self.pubsub_msg_count += 1
            counter["done"] += 1
            
            # Evaluasi logika mandiri Node ketika menerima langganan pesan
            if target == "AC":
                if temp >= 25 and not self.ac_status:
                    self.ac_status = True
                    self.update_ac_visual(True)
                    self.log("PubSub: Subscriber [AC] Menerima Notifikasi -> Suhu Panas (>=25), Menyalakan Mesin.")
                elif temp < 25 and self.ac_status:
                    self.ac_status = False
                    self.update_ac_visual(False)
                    self.log("PubSub: Subscriber [AC] Menerima Notifikasi -> Suhu Dingin (<25), Mematikan Mesin.")
            
            if target == "APP":
                self.update_node_text("APP", f"Aplikasi Pengguna\n(Suhu: {temp}°C)")
            
            # Jika semua subscriber sudah mendapatkan data, catat latensinya
            if counter["done"] == 2:
                latency = int((time.time() - start_time) * 1000)
                self.lbl_ps_metric.config(text=f"Total Pesan Pub-Sub: {self.pubsub_msg_count} | Latensi Terakhir: {latency} ms")
                self.log(f"PubSub Selesai. Latensi Total: {latency}ms.")

        # Memulai event PubSub dengan memindahkan data dari SENSOR ke HUB
        self.animate_packet("SENSOR", "HUB", "green", step1_done)

if __name__ == "__main__":
    root = tk.Tk()
    app = SmartHomeSim(root)
    root.mainloop()