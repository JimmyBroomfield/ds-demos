import os
import time
os.environ["DEEPFACE_HOME"] = "/root"
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

import streamlit as st
from streamlit_webrtc import webrtc_streamer, WebRtcMode, RTCConfiguration
import cv2
import av
import numpy as np
import tensorflow as tf
from deepface import DeepFace
from deepface.modules import modeling
import queue

# --- 1. GPU & MODEL WARMUP ---
@st.cache_resource
def load_and_warmup():
    # Force GPU memory growth to prevent startup hangs
    physical_devices = tf.config.list_physical_devices('GPU')
    print(f"Physical Devices: {physical_devices}")
    if physical_devices:
        try:
            for gpu in physical_devices:
                tf.config.experimental.set_memory_growth(gpu, True)
        except RuntimeError as e:
            print(f"GPU Growth Error: {e}")

    # Fix for UnimplementedError: Build 'Emotion' as a facial attribute task
    modeling.build_model(task='facial_attribute', model_name='Emotion')
    
    # Warm up inference
    blank_img = np.zeros((480, 640, 3), dtype=np.uint8)
    DeepFace.analyze(blank_img, actions=['emotion'], enforce_detection=False)
    return True

st.set_page_config(page_title="Emotion Checker", layout="wide")

with st.spinner("🔮 AI Emotion Checker is waking up..."):
    load_and_warmup()

# --- 2. CONFIG ---
MOOD_MAP = {
    "happy": "😊 SUPER HAPPY!",
    "sad": "😢 A LITTLE SAD",
    "fear": "😨 SCARED!",
    "angry": "😠 GRUMPY FACE",
    "surprise": "😲 WOW! SURPRISE!",
    "neutral": "😐 JUST CHILLING",
    "disgust": "🤢 YUCKY!",
}

result_queue = queue.Queue()

# --- 3. VISION PIPELINE ---
def video_frame_callback(frame):
    img = frame.to_ndarray(format="bgr24")
    try:
        # GPU handles this analysis in milliseconds
        results = DeepFace.analyze(img, actions=['emotion'], enforce_detection=False, detector_backend='opencv')
        if results:
            res = results[0]
            emotion = res['dominant_emotion']
            result_queue.put(emotion)
            
            # Draw box
            x, y, w, h = res['region']['x'], res['region']['y'], res['region']['w'], res['region']['h']
            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 4)
    except:
        pass
    return av.VideoFrame.from_ndarray(img, format="bgr24")

# --- 4. UI LAYOUT ---
st.title("🤖 The Emotion Detector")

col1, col2 = st.columns([2, 1])

with col1:
    ctx = webrtc_streamer(
        key="magic-mirror",
        mode=WebRtcMode.SENDRECV,
        rtc_configuration=RTCConfiguration({"iceServers": [{"urls": ["stun:stun.l.google.com:19302"]}]}),
        video_frame_callback=video_frame_callback,
        media_stream_constraints={"video": True, "audio": False},
        async_processing=True,
    )

with col2:
    emoji_placeholder = st.empty()
    status_placeholder = st.empty()
    
    # This loop manages the "pacing" of the demo
    while ctx.state.playing:
        try:
            # 1. Grab the latest mood from the queue
            current_mood = result_queue.get(timeout=1)
            
            # 2. Clear out any "old" moods that piled up in the queue 
            # so we don't fall behind the real-time video
            while not result_queue.empty():
                current_mood = result_queue.get()

            # 3. Update the UI
            display_text = MOOD_MAP.get(current_mood, "🤔 THINKING...")
            emoji_placeholder.markdown(
                f"<h1 style='text-align: center; font-size: 150px;'>{display_text.split()[0]}</h1>", 
                unsafe_allow_html=True
            )
            status_placeholder.markdown(f"<h2 style='text-align: center;'>{display_text}</h2>", unsafe_allow_html=True)
            
            # 4. PAUSE: This is the magic "pacing" line (500ms)
            time.sleep(0.5) 
            
        except queue.Empty:
            continue
