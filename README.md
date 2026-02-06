
# Fun Data Science Demos

This repository contains two interactive web applications designed as a fun introduction to data science for children:

- **Emotion App:** A real-time emotion recognition app using your webcam and AI (DeepFace + TensorFlow). Kids can see how computers "guess" feelings from faces!
- **Toy Prediction App:** A playful demo where children use clues (like holidays and eating vegetables) to guess how many toys will be sold. This helps kids understand how data and clues can be used to make predictions, just like a data scientist!

Both apps are built with Python, Streamlit, and leverage GPU acceleration for fast AI inference.

## Features
- Real-time emotion recognition (webcam)
- Toy sales prediction game for kids
- Streamlit web interface
- GPU support via TensorFlow (CUDA)
- Dockerized for easy deployment

## Requirements
- Docker with NVIDIA Container Toolkit (for GPU support)
- NVIDIA GPU and drivers (on host)

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/JimmyBroomfield/ds-demos.git
cd ds-demos
```

### 2. Build and start the dev container
If using VS Code Dev Containers, simply reopen in container. Otherwise, build manually:
```bash
docker build -t ds-demos .
docker run --gpus all -p 8501:8501 ds-demos
```

### 3. Run the applications
You can launch either app using the Makefile:

- To run the Emotion Detector:
	```bash
	make run-emotion
	```
- To run the Toy Prediction Demo:
	```bash
	make run-toy
	```

Or run directly with Streamlit:
```bash
streamlit run emotion_app.py
# or
streamlit run toy_prediction_app.py
```

### 4. Check GPU availability
To verify TensorFlow can access the GPU:
```bash
make gpu-check
```

## File Structure
- `emotion_app.py` — Emotion recognition Streamlit app
- `toy_prediction_app.py` — Toy sales prediction demo for kids
- `pyproject.toml` — Python dependencies
- `.devcontainer/Dockerfile` — Dev container and deployment Dockerfile

## Troubleshooting
- Ensure your host has the NVIDIA driver and Docker is set up with the NVIDIA Container Toolkit.
- If you see messages like `Could not find cuda drivers on your machine, GPU will not be used.`, check your host setup.

## License
This project is licensed under the MIT License (c) 2026 James Broomfield.

It uses DeepFace, which is also licensed under the MIT License (c) 2019 Sefik Ilkin Serengil. See the LICENSE file for full details. Any redistribution or modification of this project must include the DeepFace license and attribution.
