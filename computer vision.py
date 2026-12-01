import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import cv2
import numpy as np
class ImageProcessor:
    def __init__(self, root):
        self.root = root
        root.title("Smart Image Enhancement and Processing System")
        root.geometry("1100x650")
        self.original = self.processed = self.photo = None
        # Top buttons
        top = tk.Frame(root, padx=10, pady=8)
        top.pack(fill="x")
        for text, cmd in [("Open Image", self.open_image), ("Save Result", self.save_image), ("Reset", self.reset)]:
            tk.Button(top, text=text, width=14, command=cmd).pack(side="left", padx=4)
        # Processing buttons on left
        tools = tk.LabelFrame(root, text="Image Processing Operations", padx=8, pady=8)
        tools.pack(side="left", anchor="nw", padx=10, pady=5)
        actions = [
            ("Grayscale", self.grayscale), ("Blur", self.blur),
            ("Sharpen", self.sharpen), ("Edge Detection", self.edges),
            ("Threshold", self.threshold), ("Brightness +", self.brightness),
            ("Rotate 90°", self.rotate), ("Resize 50%", self.resize_half)
        ]
        for i, (label, callback) in enumerate(actions):
            tk.Button(tools, text=label, width=15, command=callback).grid(
                row=i//4, column=i%4, padx=4, pady=4)
        # Image preview
        self.canvas = tk.Label(root, text="Open an image to begin",
                              bg="#eeeeee", font=("Arial", 14))
        self.canvas.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        self.status = tk.Label(root, text="Ready", anchor="w")
        self.status.pack(side="bottom", fill="x", padx=10, pady=8)
    def open_image(self):
        path = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp *.tif")])
        if not path: return
        image = cv2.imread(path)
        if image is None:
            messagebox.showerror("Error", "Could not open this image.")
            return
        self.original = self.processed = image.copy()
        self.show_image()
        self.status.config(text=f"Loaded: {os.path.basename(path)}")
    def require_image(self):
        if self.processed is None:
            messagebox.showinfo("Image Required", "Please open an image first.")
            return False
        return True
    def apply(self, name, operation):
        if not self.require_image(): return
        try:
            self.processed = operation(self.processed)
            self.show_image()
            self.status.config(text=f"Applied: {name}")
        except Exception as error:
            messagebox.showerror("Processing Error", str(error))
    def grayscale(self):
        self.apply("Grayscale", lambda im: im if len(im.shape)==2 else
                  cv2.cvtColor(im, cv2.COLOR_BGR2GRAY))
    def blur(self):
        self.apply("Blur", lambda im: cv2.GaussianBlur(im, (9,9), 0))
    def sharpen(self):
        kernel = np.array([[0,-1,0],[-1,5,-1],[0,-1,0]])
        self.apply("Sharpen", lambda im: cv2.filter2D(im, -1, kernel))
    def edges(self):
        self.apply("Edge Detection", lambda im: cv2.Canny(
            im if len(im.shape)==2 else cv2.cvtColor(im, cv2.COLOR_BGR2GRAY),
            100, 200))
    def threshold(self):
        self.apply("Threshold", lambda im: cv2.threshold(
            im if len(im.shape)==2 else cv2.cvtColor(im, cv2.COLOR_BGR2GRAY),
            127, 255, cv2.THRESH_BINARY)[1])
    def brightness(self):
        self.apply("Brightness", lambda im: cv2.convertScaleAbs(im, beta=35))
    def rotate(self):
        self.apply("Rotate 90°", lambda im: cv2.rotate(
            im, cv2.ROTATE_90_CLOCKWISE))
    def resize_half(self):
        self.apply("Resize 50%", lambda im: cv2.resize(
            im, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA))
    def reset(self):
        if self.original is not None:
            self.processed = self.original.copy()
            self.show_image()
            self.status.config(text="Original image restored")
    def show_image(self):
        if self.processed is None: return
        im = self.processed
        im = cv2.cvtColor(im, cv2.COLOR_GRAY2RGB) if len(im.shape)==2 else cv2.cvtColor(im, cv2.COLOR_BGR2RGB)
        im = Image.fromarray(im)
        im.thumbnail((700, 450))
        self.photo = ImageTk.PhotoImage(im)
        self.canvas.config(image=self.photo, text="")
    def save_image(self):
        if not self.require_image(): return
        path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG Image","*.png"),("JPEG Image","*.jpg"),("BMP Image","*.bmp")])
        if path:
            if cv2.imwrite(path, self.processed):
                self.status.config(text=f"Saved: {path}")
                messagebox.showinfo("Success", "Processed image saved successfully.")
            else:
                messagebox.showerror("Error", "Could not save the image.")
if __name__ == "__main__":
    root = tk.Tk()
    app = ImageProcessor(root)
    root.mainloop()
