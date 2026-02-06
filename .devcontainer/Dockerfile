# Use devel image to include CUDA headers and libraries
FROM nvidia/cuda:12.3.2-devel-ubuntu22.04

ENV DEBIAN_FRONTEND=noninteractive

# Install Python 3.12 and the EXACT libraries TensorFlow is looking for
RUN apt-get update && apt-get install -y software-properties-common && \
    add-apt-repository ppa:deadsnakes/ppa -y && \
    apt-get update && apt-get install -y \
    python3.12 python3.12-venv python3.12-dev python3-pip \
    libgl1-mesa-glx libglib2.0-0 libgtk2.0-dev pkg-config \
    libcudnn8 libcudnn8-dev libcusolver-12-3 libcublas-12-3 \
    git \
    && rm -rf /var/lib/apt/lists/*

# Help TensorFlow find the GPU libraries inside the container
ENV LD_LIBRARY_PATH=/usr/local/cuda/lib64:/usr/lib/x86_64-linux-gnu:$LD_LIBRARY_PATH

# Setup uv for fast package management
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/
WORKDIR /workspaces/emotion_app
RUN ln -sf /usr/bin/python3.12 /usr/bin/python3
