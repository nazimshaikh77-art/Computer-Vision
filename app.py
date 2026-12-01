
import streamlit as st
import cv2
import numpy as np
from PIL import Image
from io import BytesIO

st.set_page_config(
    page_title="Smart Image Processing",
    page_icon="📷",
    layout="wide"
)

st.title("📷 Smart Image Enhancement and Processing System")
st.write("Upload an image and apply different computer vision operations.")

uploaded_file = st.file_uploader(
    "Upload an image",
    type=["png", "jpg", "jpeg", "bmp"]
)

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")
    original = np.array(image)
    processed = original.copy()

    operation = st.selectbox(
        "Select Image Processing Operation",
        [
            "Original",
            "Grayscale",
            "Blur",
            "Sharpen",
            "Edge Detection",
            "Threshold",
            "Brightness",
            "Rotate 90°",
            "Resize 50%"
        ]
    )

    if operation == "Grayscale":
        processed = cv2.cvtColor(
            original, cv2.COLOR_RGB2GRAY
        )

    elif operation == "Blur":
        processed = cv2.GaussianBlur(
            original, (9, 9), 0
        )

    elif operation == "Sharpen":
        kernel = np.array([
            [0, -1, 0],
            [-1, 5, -1],
            [0, -1, 0]
        ])
        processed = cv2.filter2D(
            original, -1, kernel
        )

    elif operation == "Edge Detection":
        gray = cv2.cvtColor(
            original, cv2.COLOR_RGB2GRAY
        )
        processed = cv2.Canny(gray, 100, 200)

    elif operation == "Threshold":
        gray = cv2.cvtColor(
            original, cv2.COLOR_RGB2GRAY
        )
        _, processed = cv2.threshold(
            gray, 127, 255, cv2.THRESH_BINARY
        )

    elif operation == "Brightness":
        processed = cv2.convertScaleAbs(
            original, beta=35
        )

    elif operation == "Rotate 90°":
        processed = cv2.rotate(
            original, cv2.ROTATE_90_CLOCKWISE
        )

    elif operation == "Resize 50%":
        processed = cv2.resize(
            original,
            None,
            fx=0.5,
            fy=0.5,
            interpolation=cv2.INTER_AREA
        )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original Image")
        st.image(original, use_container_width=True)

    with col2:
        st.subheader("Processed Image")
        st.image(processed, use_container_width=True)

    output = Image.fromarray(processed)
    buffer = BytesIO()
    output.save(buffer, format="PNG")

    st.download_button(
        "⬇️ Download Processed Image",
        data=buffer.getvalue(),
        file_name="processed_image.png",
        mime="image/png"
    )

else:
    st.info("Please upload an image to get started.")
