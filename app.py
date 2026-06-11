import os
import sys
import time
import sounddevice as sd
import numpy as np
import whisper
import scipy.io.wavfile as wav
from deep_translator import GoogleTranslator
import customtkinter as ctk

# RĘCZNE WSKAZANIE DROGI DO FFMEPG (tak jak działało)
ffmpeg_path = r"C:\ffmpeg\bin"
os.environ["PATH"] += os.pathsep + ffmpeg_path

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

def nagraj_i_tlumacz():
    przycisk.configure(text="🎤 Przygotuj się...", state="disabled")
    okno.update()
    
    for i in range(3, 0, -1):
        etykieta_statusu.configure(text=f"⏱️ Mikrofon ruszy za: {i}")
        okno.update()
        time.sleep(1)
        
    etykieta_statusu.configure(text="🔴 MÓW TERAZ! (Masz 5 sekund)...")
    przycisk.configure(text="🔴 Nagrywanie...")
    okno.update()
    
    czestotliwosc = 44100  
    sekundy = 5            
    nagranie = sd.rec(int(sekundy * czestotliwosc), samplerate=czestotliwosc, channels=1, dtype='float32')
    sd.wait()  
    
    etykieta_statusu.configure(text="🟢 Nagrywanie zakończone. AI analizuje głos...")
    okno.update()
    
    wav.write("nagranie.wav", czestotliwosc, (nagranie * 32767).astype(np.int16))
    
    model = whisper.load_model("base")
    wynik_whisper = model.transcribe("nagranie.wav", fp16=False)
    tekst_pl = wynik_whisper["text"]
    
    pole_pl.delete("1.0", "end")
    pole_pl.insert("1.0", tekst_pl)
    okno.update()
    
    etykieta_statusu.configure(text="🌍 Tłumaczenie na język angielski...")
    okno.update()
    tlumaczenie_en = GoogleTranslator(source='auto', target='en').translate(tekst_pl)
    
    pole_en.delete("1.0", "end")
    pole_en.insert("1.0", tlumaczenie_en)
    
    etykieta_statusu.configure(text="✅ Gotowe! Możesz nagrać kolejną frazę.")
    przycisk.configure(text="🎤 Nagraj i Przetłumacz", state="normal")

okno = ctk.CTk()
okno.title(" Translator AI 🤖")
okno.geometry("600x550")

tytul = ctk.CTkLabel(okno, text="GŁOSOWY TRANSLATOR AI", font=("Arial", 20, "bold"))
tytul.pack(pady=15)

przycisk = ctk.CTkButton(okno, text="🎤 Nagraj i Przetłumacz", font=("Arial", 16, "bold"), height=50, command=nagraj_i_tlumacz)
przycisk.pack(pady=10, fill="x", padx=40)

etykieta_statusu = ctk.CTkLabel(okno, text="Kliknij przycisk powyżej, aby zacząć.", font=("Arial", 13, "italic"))
etykieta_statusu.pack(pady=5)

etykieta_pl = ctk.CTkLabel(okno, text="Tekst po polsku:", font=("Arial", 12, "bold"))
etykieta_pl.pack(anchor="w", padx=40, pady=(10, 0))
pole_pl = ctk.CTkTextbox(okno, height=100, font=("Arial", 14))
pole_pl.pack(fill="x", padx=40, pady=5)

etykieta_en = ctk.CTkLabel(okno, text="Tłumaczenie na angielski (EN):", font=("Arial", 12, "bold"))
etykieta_en.pack(anchor="w", padx=40, pady=(10, 0))
pole_en = ctk.CTkTextbox(okno, height=100, font=("Arial", 14))
pole_en.pack(fill="x", padx=40, pady=5)

stopka = ctk.CTkLabel(okno, text="Projekt AI - 2026", font=("Arial", 10))
stopka.pack(side="bottom", pady=10)

okno.mainloop()