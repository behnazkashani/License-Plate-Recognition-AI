# ==================================
# License Plate Recognition AI
# Main File
# ==================================

from plate_processing import process_plate
from ocr_plate import read_plate


def main():

    print("==============================")
    print("🚗 License Plate Recognition AI")
    print("==============================")

    image_path = "ax.jpg"


    # Step 1: Image Processing
    processed_image = process_plate(image_path)


    if processed_image is None:
        print("❌ پردازش تصویر ناموفق بود")
        return


    # Step 2: OCR
    read_plate(processed_image)



if __name__ == "__main__":
    main()