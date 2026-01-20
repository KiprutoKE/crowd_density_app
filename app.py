import streamlit as st
import cv2
import pandas as pd
from detector import PersonDetector
from density import calculate_density
from datetime import datetime

st.set_page_config(page_title="Crowd Density Tool", layout="wide")

st.title("Crowd Density Estimation Tool")

area_m2 = st.slider("Observed Area (m²)", 10, 500, 50)

start = st.button("Start Webcam")
stop = st.button("Stop")

frame_window = st.image([])

detector = PersonDetector()

log_file = "data/density_log.csv"

if start:
    cap = cv2.VideoCapture(0)

    while cap.isOpened():
        if stop:
            break

        ret, frame = cap.read()
        if not ret:
            break

        boxes = detector.detect(frame)
        people_count = len(boxes)

        for box in boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cv2.rectangle(frame, (x1,y1), (x2,y2), (0,255,0), 2)

        density = calculate_density(people_count, area_m2)

        cv2.putText(frame, f"People: {people_count}", (20,40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)

        cv2.putText(frame, f"Density: {density} ppl/m2", (20,80),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255,0,0), 2)

        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frame_window.image(frame)

        record = {
            "time": datetime.now(),
            "people": people_count,
            "density": density
        }

        pd.DataFrame([record]).to_csv(
            log_file, mode="a", header=not pd.io.common.file_exists(log_file), index=False
        )

    cap.release()

st.subheader("Analytics")

if st.button("Load Report"):
    df = pd.read_csv(log_file, names=["time", "people", "density"])
    st.dataframe(df)
    st.line_chart(df["density"])
