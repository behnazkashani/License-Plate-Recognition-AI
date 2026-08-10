import cv2


def process_plate(image_path):

    img = cv2.imread(image_path)

    if img is None:
        print("❌ تصویر پیدا نشد")
        return None

    print("Image size:", img.shape)
    print("✅ تصویر دریافت شد")


    # Resize
    img = cv2.resize(
        img,
        None,
        fx=3,
        fy=3,
        interpolation=cv2.INTER_CUBIC
    )


    # Gray
    gray = cv2.cvtColor(
        img,
        cv2.COLOR_BGR2GRAY
    )


    # Noise Reduction
    gray = cv2.bilateralFilter(
        gray,
        11,
        17,
        17
    )


    # Threshold
    thresh = cv2.threshold(
        gray,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )[1]


    output = "processed_plate.jpg"

    cv2.imwrite(
        output,
        thresh
    )

    print("✅ پردازش پلاک انجام شد")

    return output