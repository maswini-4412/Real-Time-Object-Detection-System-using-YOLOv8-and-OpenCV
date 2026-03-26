from ultralytics import YOLO
import cv2

# Load YOLO model
model = YOLO("yolov8n.pt")

# Load image
image = cv2.imread("images/Background-Subtraction-Tutorial_merged.gif")   

# Run detection 
results = model(image)

# results 
annotated_image = results[0].plot()

# Show output
cv2.imshow("YOLO Image Detection", annotated_image)
cv2.waitKey(0)
cv2.destroyAllWindows() 