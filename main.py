import tkinter as tk
from tkinter import ttk, messagebox

from scraper import build_url, get_listings
from exporter import export_to_excel


# Main app class (UI + logic)
class CarScraperApp:

    def __init__(self, root):
        self.root = root

        # Window
        self.root.title("Car Website Scraper")
        self.root.geometry("800x500")
        self.root.resizable(False, False)

        # Store results globally for export
        self.listings = []

        self.create_widgets()

    def create_widgets(self):

        title_label = tk.Label(
            self.root,
            text="Car Website Scraper",
            font=("Arial", 18, "bold")
        )
        title_label.pack(pady=10)

        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=10)


        # Car make dropdown
        tk.Label(input_frame, text="Make:").grid(row=0, column=0, padx=5, pady=5, sticky="e")

        self.make_combo = ttk.Combobox(
            input_frame,
            values=["Toyota", "Honda", "Ford", "BMW", "Audi", "Hyundai", "Nissan", "Kia"],
            state="readonly",
            width=20
        )
        self.make_combo.grid(row=0, column=1, padx=5, pady=5)
        self.make_combo.set("toyota")  # default value

        # Car model input
        tk.Label(input_frame, text="Model:").grid(row=0, column=2, padx=5, pady=5, sticky="e")

        self.model_entry = tk.Entry(input_frame, width=22)
        self.model_entry.grid(row=0, column=3, padx=5, pady=5)
        self.model_entry.insert(0, "corolla")

        # Location input
        tk.Label(input_frame, text="Location:").grid(row=1, column=0, padx=5, pady=5, sticky="e")

        self.location_entry = tk.Entry(input_frame, width=22)
        self.location_entry.grid(row=1, column=1, padx=5, pady=5)
        self.location_entry.insert(0, "Toronto, ON")

        # Max price input
        tk.Label(input_frame, text="Max Price:").grid(row=1, column=2, padx=5, pady=5, sticky="e")

        self.price_entry = tk.Entry(input_frame, width=22)
        self.price_entry.grid(row=1, column=3, padx=5, pady=5)
        self.price_entry.insert(0, "30000")

        # Max mileage input
        tk.Label(input_frame, text="Max Mileage:").grid(row=2, column=0, padx=5, pady=5, sticky="e")

        self.mileage_entry = tk.Entry(input_frame, width=22)
        self.mileage_entry.grid(row=2, column=1, padx=5, pady=5)
        self.mileage_entry.insert(0, "80000")

        # -------- BUTTONS --------

        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        # Search button
        search_button = tk.Button(button_frame, text="Search", width=15, command=self.search_cars)
        search_button.grid(row=0, column=0, padx=10)

        # Export button (saves results to Excel)
        export_button = tk.Button(button_frame, text="Export to Excel", width=15, command=self.export_results)
        export_button.grid(row=0, column=1, padx=10)

        # -------- RESULTS TABLE --------

        columns = ("Title", "Price", "Mileage")

        self.tree = ttk.Treeview(self.root, columns=columns, show="headings", height=15)

        self.tree.heading("Title", text="Title")
        self.tree.heading("Price", text="Price")
        self.tree.heading("Mileage", text="Mileage")

        self.tree.column("Title", width=420)
        self.tree.column("Price", width=150)
        self.tree.column("Mileage", width=150)

        self.tree.pack(pady=10)


    def search_cars(self):

        make = self.make_combo.get().strip().lower()
        model = self.model_entry.get().strip().lower()
        location = self.location_entry.get().strip()
        max_price = self.price_entry.get().strip()
        max_mileage = self.mileage_entry.get().strip()

        if not make or not model or not location or not max_price or not max_mileage:
            messagebox.showerror("Input Error", "Please fill in all fields.")
            return

        if not max_price.isdigit() or not max_mileage.isdigit():
            messagebox.showerror("Input Error", "Max Price and Max Mileage must be numbers.")
            return

        try:
            url = build_url(make, model, location, max_price, max_mileage)
            self.listings = get_listings(url)

            for row in self.tree.get_children():
                self.tree.delete(row)

            if not self.listings:
                messagebox.showinfo("No Results", "No listings found or page structure may have changed.")
                return

            for car in self.listings:
                self.tree.insert("", tk.END, values=(car["Title"], car["Price"], car["Mileage"]))

            messagebox.showinfo("Success", f"Found {len(self.listings)} listings.")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def export_results(self):

        if not self.listings:
            messagebox.showwarning("No Data", "No listings to export. Please search first.")
            return

        try:
            filename = export_to_excel(self.listings)
            messagebox.showinfo("Export Successful", f"Data exported to {filename}")
        except Exception as e:
            messagebox.showerror("Export Error", str(e))


if __name__ == "__main__":
    root = tk.Tk()
    app = CarScraperApp(root)
    root.mainloop()