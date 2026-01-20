# Crowd Density Estimation Tool

A real-time crowd density estimation application built with Streamlit, OpenCV, and YOLOv8. This tool uses computer vision to detect people in a webcam feed and calculates crowd density based on the observed area.

## Features

- Real-time person detection using YOLOv8
- Adjustable observed area for density calculation
- Live webcam feed with bounding boxes around detected people
- Density logging and analytics dashboard
- Simple Streamlit web interface

## Installation

1. Clone the repository:

   ```
   git clone https://github.com/kiprutoKE/crowd_density_app.git
   cd crowd_density_app
   ```

2. Install the required dependencies:

   ```
   pip install -r requirements.txt
   ```

3. Download the YOLOv8 model (yolov8n.pt) and place it in the project root or models/ directory.

## Usage

1. Run the Streamlit app:

   ```
   streamlit run app.py
   ```

2. Open your web browser and navigate to the provided URL (usually http://localhost:8501).

3. Adjust the observed area using the slider.

4. Click "Start Webcam" to begin real-time detection.

5. View the live feed with detected people and density information.

6. Click "Stop" to end the webcam session.

7. Use "Load Report" to view logged density data and analytics.

## Project Structure

- `app.py`: Main Streamlit application
- `detector.py`: Person detection class using YOLOv8
- `density.py`: Density calculation function
- `utils.py`: Utility functions (if any)
- `requirements.txt`: Python dependencies
- `data/`: Directory for data files (e.g., density_log.csv)
- `models/`: Directory for model files (e.g., yolov8n.pt)

## Dependencies

- streamlit
- opencv-python
- ultralytics (for YOLOv8)
- pandas
- numpy

## How It Works

1. The application captures frames from the webcam.
2. YOLOv8 model detects people in each frame.
3. Bounding boxes are drawn around detected individuals.
4. Density is calculated as people per square meter based on the user-defined area.
5. Real-time statistics are displayed on the video feed.
6. Density data is logged to a CSV file for later analysis.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.
