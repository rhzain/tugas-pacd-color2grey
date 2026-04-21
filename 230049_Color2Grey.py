"""Program konversi citra RGB ke gray level.

Muhammad Raihan Rizky Zain - 140810230049
"""

import streamlit as st
import numpy as np
from PIL import Image

def convert_to_grayscale(img_array, method):
    """Fungsi untuk mengkonversi citra RGB ke Grayscale dengan berbagai metode."""
    if method == "Luminance (0.299R + 0.587G + 0.114B)":
        return (0.299 * img_array[:,:,0] + 0.587 * img_array[:,:,1] + 0.114 * img_array[:,:,2]).astype(np.uint8)
    elif method == "Average ((R+G+B)/3)":
        return np.mean(img_array, axis=2).astype(np.uint8)
    elif method == "Lightness ((max(R,G,B) + min(R,G,B))/2)":
        img_float = img_array.astype(np.float32)
        return ((np.max(img_float, axis=2) + np.min(img_float, axis=2)) / 2).astype(np.uint8)
    elif method == "Value (max(R,G,B))":
        return np.max(img_array, axis=2).astype(np.uint8)
    elif method == "Red Channel Only":
        return img_array[:,:,0]
    elif method == "Green Channel Only":
        return img_array[:,:,1]
    elif method == "Blue Channel Only":
        return img_array[:,:,2]

def main():
    st.set_page_config(page_title="Color2Grey Converter", layout="wide")
    
    st.title("RGB to Grayscale Converter Application")
    st.markdown("**Muhammad Raihan Rizky Zain - 140810230049**")
    st.write("Aplikasi ini mendemonstrasikan berbagai metode konversi citra berwarna (RGB) menjadi citra keabuan (Grayscale).")
    
    # Upload File
    uploaded_file = st.file_uploader("Upload Gambar Anda (JPG/PNG)", type=["jpg", "jpeg", "png", "bmp"])
    
    if uploaded_file is not None:
        try:
            # Membaca gambar
            image = Image.open(uploaded_file).convert("RGB")
            img_array = np.array(image)
        except Exception as e:
            st.error(f"Error dalam memuat gambar: {e}")
            return
        
        # Opsi metode konversi
        methods = [
            "Luminance (0.299R + 0.587G + 0.114B)",
            "Average ((R+G+B)/3)",
            "Lightness ((max(R,G,B) + min(R,G,B))/2)",
            "Value (max(R,G,B))",
            "Red Channel Only",
            "Green Channel Only",
            "Blue Channel Only"
        ]
        st.header("Pengaturan Konversi")
        selected_method = st.selectbox("Pilih Metode Grayscale:", methods)

        # Penjelasan metode
        method_desc = {
            "Luminance (0.299R + 0.587G + 0.114B)": "**Luminance**: Memperhitungkan sensitivitas mata manusia, di mana warna hijau terlihat lebih terang dibanding merah dan biru. Metode ini paling sering digunakan.",
            "Average ((R+G+B)/3)": "**Average**: Menghitung rata-rata dari nilai Red, Green, dan Blue secara langsung tanpa pemberian bobot tertentu.",
            "Lightness ((max(R,G,B) + min(R,G,B))/2)": "**Lightness**: Menjumlahkan warna paling dominan (maksimal) dan paling lemah (minimal) pada piksel tersebut, kemudian dibagi dua.",
            "Value (max(R,G,B))": "**Value**: Hanya menggunakan nilai dari kanal warna yang paling kuat (maksimum) di antara Red, Green, dan Blue.",
            "Red Channel Only": "**Red Channel**: Mengekstrak dan menampilkan nilai intensitas dari kanal Merah saja, sementara kanal Hijau dan Biru diabaikan.",
            "Green Channel Only": "**Green Channel**: Mengekstrak dan menampilkan nilai intensitas dari kanal Hijau saja, sementara kanal Merah dan Biru diabaikan.",
            "Blue Channel Only": "**Blue Channel**: Mengekstrak dan menampilkan nilai intensitas dari kanal Biru saja, sementara kanal Merah dan Hijau diabaikan."
        }
        st.info(method_desc[selected_method])
        
        # Konversi gambar di saat real-time, atau dengan tombol
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Gambar Asli (RGB)")
            st.image(image, use_container_width=True)
            
        with col2:
            st.subheader(f"Hasil Konversi Grayscale:")
            # Melakukan konversi menggunakan numpy array
            gray_array = convert_to_grayscale(img_array, selected_method)
            
            # Tampilkan menggunakan st.image yang mendukung array 2D secara langsung (dianggap sebagai greyscale)
            st.image(gray_array, use_container_width=True)

if __name__ == "__main__":
    main()
