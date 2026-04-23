import tkinter as tk
from tkinter import messagebox

# DATABASE GEJALA
gejala_list = [
    ("G1", "Nafas abnormal"),
    ("G2", "Suara serak"),
    ("G3", "Perubahan kulit"),
    ("G4", "Telinga penuh"),
    ("G5", "Nyeri bicara menelan"),
    ("G6", "Nyeri tenggorokan"),
    ("G7", "Nyeri leher"),
    ("G8", "Pendarahan hidung"),
    ("G9", "Telinga berdenging"),
    ("G10", "Air liur menetes"),
    ("G11", "Perubahan suara"),
    ("G12", "Sakit kepala"),
    ("G13", "Nyeri pinggir hidung"),
    ("G14", "Vertigo"),
    ("G15", "Getah bening"),
    ("G16", "Leher bengkak"),
    ("G17", "Hidung tersumbat"),
    ("G18", "Infeksi sinus"),
    ("G19", "Berat badan turun"),
    ("G20", "Nyeri telinga"),
    ("G21", "Selaput lendir merah"),
    ("G22", "Benjolan leher"),
    ("G23", "Tubuh tidak seimbang"),
    ("G24", "Bola mata bergerak"),
    ("G25", "Nyeri wajah"),
    ("G26", "Dahi sakit"),
    ("G27", "Batuk"),
    ("G28", "Tumbuh di mulut"),
    ("G29", "Benjolan di leher"),
    ("G30", "Nyeri antara mata"),
    ("G31", "Radang gendang telinga"),
    ("G32", "Tenggorokan gatal"),
    ("G33", "Hidung meler"),
    ("G34", "Tuli"),
    ("G35", "Mual muntah"),
    ("G36", "Letih lesu"),
    ("G37", "Demam"),
]

# DATABASE PENYAKIT
penyakit_db = {
    "Tonsilitis": {"G37","G12","G5","G27","G6","G21"},
    "Sinusitis Maksilaris": {"G37","G12","G27","G17","G33","G36","G29"},
    "Sinusitis Frontalis": {"G37","G12","G27","G17","G33","G36","G21","G26"},
    "Sinusitis Etmoidalis": {"G37","G12","G27","G17","G33","G36","G21","G30","G13","G26"},
    "Sinusitis Sfenoidalis": {"G37","G12","G27","G17","G33","G36","G29","G7"},
    "Abses Peritonsiler": {"G37","G12","G6","G15","G2","G29","G10"},
    "Faringitis": {"G37","G5","G6","G7","G15"},
    "Kanker Laring": {"G5","G27","G6","G15","G2","G19","G1"},
    "Deviasi Septum": {"G37","G17","G20","G8","G18","G25"},
    "Laringitis": {"G37","G5","G15","G16","G32"},
    "Kanker Kepala & Leher": {"G5","G22","G8","G28","G3","G11"},
    "Otitis Media Akut": {"G37","G20","G35","G31"},
    "Contact Ulcers": {"G5","G2"},
    "Abses Parafaringeal": {"G5","G16"},
    "Barotitis Media": {"G12","G20"},
    "Kanker Nasofaring": {"G17","G8"},
    "Kanker Tonsil": {"G6","G29"},
    "Neuronitis Vestibularis": {"G35","G24"},
    "Meniere": {"G20","G35","G14","G4"},
    "Tumor Syaraf Pendengaran": {"G12","G34","G23"},
    "Kanker Leher Metastatik": {"G29"},
    "Osteosklerosis": {"G34","G9"},
    "Vertigo Postular": {"G24"},
}

# APLIKASI
class SistemPakar:
    def __init__(self, root):
        self.root = root
        self.root.title("Diagnosa Penyakit THT")
        self.root.geometry("500x300")

        self.index = 0
        self.jawaban = []

        self.label = tk.Label(root, text="Klik mulai untuk diagnosa", font=("Arial", 12))
        self.label.pack(pady=20)

        self.btn_mulai = tk.Button(root, text="Mulai", command=self.mulai)
        self.btn_mulai.pack()

        self.frame = tk.Frame(root)

        self.btn_ya = tk.Button(self.frame, text="Ya", width=10,
                                command=lambda: self.jawab("y"))
        self.btn_tidak = tk.Button(self.frame, text="Tidak", width=10,
                                   command=lambda: self.jawab("t"))

        self.btn_ya.pack(side=tk.LEFT, padx=10)
        self.btn_tidak.pack(side=tk.LEFT, padx=10)

    def mulai(self):
        self.index = 0
        self.jawaban = []

        self.btn_mulai.pack_forget()
        self.frame.pack(pady=20)

        self.tanya()

    def tanya(self):
        if self.index < len(gejala_list):
            kode, teks = gejala_list[self.index]
            self.label.config(text=teks)
        else:
            self.hasil()

    def jawab(self, res):
        if res == "y":
            kode = gejala_list[self.index][0]
            self.jawaban.append(kode)

        self.index += 1
        self.tanya()

    def hasil(self):
        hasil = []

        for penyakit, gejala in penyakit_db.items():
            if all(g in self.jawaban for g in gejala):
                hasil.append(penyakit)

        if hasil:
            teks = "Diagnosa:\n\n"
            for h in hasil:
                teks += f"- {h}\n"
        else:
            teks = "Tidak ditemukan penyakit yang cocok."

        messagebox.showinfo("Hasil", teks)

        # reset
        self.frame.pack_forget()
        self.btn_mulai.pack()
        self.label.config(text="Selesai. Ulangi?")

# MAIN
if __name__ == "__main__":
    root = tk.Tk()
    app = SistemPakar(root)
    root.mainloop()