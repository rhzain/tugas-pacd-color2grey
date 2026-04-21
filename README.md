# RGB to Grayscale Converter Application

This application demonstrates various methods for converting a color image (RGB) to a grayscale image (Grayscale). It is built using Python and Streamlit.

## Features

- Multiple conversion methods:
  - Luminance (0.299R + 0.587G + 0.114B)
  - Average ((R+G+B)/3)
  - Lightness ((max(R,G,B) + min(R,G,B))/2)
  - Value (max(R,G,B))
  - Red Channel Only
  - Green Channel Only
  - Blue Channel Only
- Real-time conversion setup.
- Easy to use web interface.

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/rhzain/tugas-pacd-color2grey.git
   cd tugas-pacd-color2grey
   ```

2. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the Streamlit application:
   ```bash
   streamlit run 230049_Color2Grey.py
   ```

## Author
**Muhammad Raihan Rizky Zain - 140810230049**
