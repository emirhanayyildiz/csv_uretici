import csv
from pathlib import Path


def generate_sample_csv(file_path, row_count=10):
    """Write a clearly synthetic sample CSV file."""
    if isinstance(row_count, bool) or not isinstance(row_count, int) or not 1 <= row_count <= 10000:
        raise ValueError("Satır sayısı 1 ile 10.000 arasında olmalıdır.")

    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as output:
        writer = csv.writer(output)
        writer.writerow(["id", "name", "surname"])
        for index in range(1, row_count + 1):
            writer.writerow([index, f"Name{index}", f"Surname{index}"])
    return path


def run_app():
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk

    root = tk.Tk()
    root.title("CSV Üretici")
    root.geometry("420x220")

    ttk.Label(root, text="Örnek CSV satır sayısı (1–10.000)").pack(pady=(18, 6))
    count_input = ttk.Spinbox(root, from_=1, to=10000, width=12)
    count_input.set("10")
    count_input.pack(pady=6)
    status = ttk.Label(root, text="Dosya yerel olarak oluşturulur.")
    status.pack(pady=8)

    def save_file():
        try:
            count = int(count_input.get())
            destination = filedialog.asksaveasfilename(
                title="CSV dosyasını kaydet",
                defaultextension=".csv",
                filetypes=[("CSV dosyaları", "*.csv")],
                initialfile="ornek-veri.csv",
            )
            if not destination:
                return
            path = generate_sample_csv(destination, count)
            status.config(text=f"Kaydedildi: {path.name} · {count} satır")
        except (OSError, ValueError) as exc:
            messagebox.showerror("Hata", str(exc))

    ttk.Button(root, text="CSV Oluştur ve Kaydet", command=save_file).pack(pady=10)
    root.mainloop()


if __name__ == "__main__":
    run_app()
