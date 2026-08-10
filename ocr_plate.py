import cv2
import easyocr


def read_plate(image_path):

    img = cv2.imread(image_path)

    if img is None:
        print("❌ تصویر OCR پیدا نشد")
        return


    reader = easyocr.Reader(
        ['fa', 'en'],
        gpu=False
    )


    results = reader.readtext(img)


    print("\n🔍 نتیجه OCR:")
    print("------------------")


    if not results:
        print("❌ متنی پیدا نشد")

    else:
        for result in results:
            text = result[1]
            confidence = result[2]

            print(
                f"Text: {text}"
            )

            print(
                f"Confidence: {confidence:.2f}"
            )