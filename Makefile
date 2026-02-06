# Default goal: show help if no command is given
.DEFAULT_GOAL := help

MODEL_DIR = ./.deepface/weights

.PHONY: help setup run-emotion run-toy gpu-check hardware-check

# Help: parse targets and headers
help: ## Show this help message
	@awk '\
		BEGIN { \
			FS = ":.*##"; \
			printf "\nUsage:\n  make \033[36m<target>\033[0m\n\n"; \
		} \
		/^[a-zA-Z0-9_-]+:.*##/ { \
			printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2; \
		} \
		/^##/ { \
			sub(/^## /, "", $$0); \
			print "\n\033[1m" $$0 "\033[0m"; \
		} \
	' $(MAKEFILE_LIST)

## Dev commands

.PHONY: setup
setup: ## Download AI models so they are ready for offline use
	@mkdir -p $(MODEL_DIR)
	@echo "📥 Downloading VGG-Face (Face Recognition)..."
	@wget -nc -O $(MODEL_DIR)/vgg_face_weights.h5 https://github.com/serengil/deepface_models/releases/download/v1.0/vgg_face_weights.h5
	@echo "📥 Downloading Emotion Model..."
	@wget -nc -O $(MODEL_DIR)/facial_expression_model_weights.h5 https://github.com/serengil/deepface_models/releases/download/v1.0/facial_expression_model_weights.h5
	@echo "✅ All models downloaded! You are ready for the demo."

.PHONY: gpu-check
gpu-check: ## Verify if the RTX 4070 Ti is detected by TensorFlow
	uv run python -c "import tensorflow as tf; print('GPUs Available:', tf.config.list_physical_devices('GPU'))"

.PHONY: hardware-check
hardware-check: ## Check GPU hardware using nvidia-smi
	nvidia-smi

## Run commands

.PHONY: run-emotion
run-emotion: ## Launch the Emotion Detection app on localhost
	uv run streamlit run emotion_app.py

.PHONY: run-toy
run-toy: ## Launch the toy Prediction app on localhost
	uv run streamlit run toy_prediction_app.py
