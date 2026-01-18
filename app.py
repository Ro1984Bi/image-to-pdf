import os
import tkinter as tk
from tkinter import filedialog  # Import the file dialog module
from reportlab.pdfgen import canvas
from pathlib import Path
from PIL import Image


class ImageToPDFConverter:
    def __init__(self, root):
        self.root = root
        self.image_paths = []
        self.output_pdf_name = tk.StringVar()
        self.selected_images_listbox = tk.Listbox(root, selectmode=tk.MULTIPLE)
        self.last_path = None

        self.initialize_ui()

    def initialize_ui(self):
        title_label = tk.Label(
            self.root, text="Image to PDF Converter", font=("Inter", 16, "bold")
        )
        title_label.pack(pady=10)

        select_images_button = tk.Button(
            self.root, text="Select Images", command=self.select_images
        )
        select_images_button.pack(pady=(0, 10))

        self.selected_images_listbox.pack(pady=(0, 10), fill=tk.BOTH, expand=True)

        label = tk.Label(self.root, text="Enter output PDF Name:")
        label.pack()

        pdf_name_entry = tk.Entry(
            self.root, textvariable=self.output_pdf_name, width=40, justify="center"
        )
        pdf_name_entry.pack()

        convert_button = tk.Button(
            self.root, text="Convert to PDF", command=self.convert_images_to_pdf
        )
        convert_button.pack(pady=(20, 40))

    def select_images(self):
        start_path = self.last_path or Path.home()
        self.image_paths = filedialog.askopenfilenames(
            title="Select Images",
            filetypes=[
                ("Image Files", "*.jpg *.png *.jpeg"),
                ("All files", "*.*"),
            ],
        )
        if self.image_paths:
            self.last_path = os.path.dirname(self.image_paths[0])

        self.update_selected_images_listbox()

    def update_selected_images_listbox(self):
        self.selected_images_listbox.delete(0, tk.END)

        for image_path in self.image_paths:
            _, image_path = os.path.split(image_path)
            self.selected_images_listbox.insert(tk.END, image_path)

    def convert_images_to_pdf(self):
        if not self.image_paths:
            return

        output_pdf_path = (
            self.output_pdf_name.get() + ".pdf"
            if self.output_pdf_name.get()
            else "output.pdf"
        )

        pdf = canvas.Canvas(output_pdf_path, pagesize=(612, 792))

        for image_path in self.image_paths:
            image = Image.open(image_path)
            available_width = 540
            available_height = 720
            scale_factor = min(
                available_width / image.width, available_height / image.height
            )

            new_width = image.width * scale_factor
            new_height = image.height * scale_factor

            x_center = (612 - new_width) / 2
            y_center = (792 - new_height) / 2

            pdf.setFillColorRGB(255, 255, 255)
            pdf.rect(0, 0, 612, 792, fill=True)
            pdf.drawInlineImage(
                image, x_center, y_center, width=new_width, height=new_height
            )
            pdf.showPage()

        pdf.save()


def main():
    root = tk.Tk()
    root.title("Image to PDF")
    app = ImageToPDFConverter(root)
    root.geometry("400x600")
    root.mainloop()


if __name__ == "__main__":
    main()
