# Vegetarian Dish Calculator (Not clean, for fun only)
A comprehensive AI-powered system for analyzing food menus. This application uses OCR (Optical Character Recognition) to extract text from documents and Local LLMs (Ollama) to classify dishes based on vegetarian criteria.

## Project Structure
- `backend/`: Microservices for OCR, LLM processing, MCP, and Gateway.
- `web_app/`: Streamlit-based user interface.
- `.menu_data/`: Example .png and .pdf files for testing.

## Configuration (Before you start)
The system uses a central .env file for all configurations.
In the root directory, change variable in a file named .env:

### Adjust Variables:
Copy and paste the following into the .env and update the values (especially the API Key) as needed:
```env
# --- LangChain Monitoring ---
LANGCHAIN_API_KEY=<your_api_key_here>
LANGCHAIN_PROJECT=<Project name>
LANGCHAIN_ENDPOINT=https://api.smith.langchain.com

# --- Local Model Settings ---
LLM_MODEL=qwen3:4b
EMBEDDING_MODEL=all-minilm:l6-v2

# --- Keywords ---
VEGETARIAN_DISHES_FILE_PATH=<path to the json file with vegetarian dishes>
VEGETARIAN_KEYWORDS=[]
NON_VEGETARIAN_KEYWORDS=[]
KEYWORD_SEARCH_SCORE=<score between 0 and 1>
```

## How to Run
### Build and Start:
Run the following command in your terminal:
```bash
docker-compose up --build
```

### Wait for Model Download:
The ollama-puller service will automatically download the required AI models. This may take a few minutes depending on your internet connection.
Access the Application:
Once the logs show the services are active, open your browser and go to:
http://localhost:8501

### Testing with Sample Data
To verify the service is working correctly, follow these steps in the Web App:
- Locate the .menu_data/ folder in this repository.
- In the Web App interface, click on the Upload area.
- Select one of the example files.
- Click "Upload & Process".
  - Extract text using the OCR service.
  - Filter content through the LLM.
  - Return a list of identified vegetarian dishes.
  - Call MCP Server to calculate the total price.
  - Display total price sum of vegetarian dishes.

# Service Overview
- Gateway: The main entry point for API requests.
- OCR Service: Handles Tesseract-based text extraction.
- LLM Service: Connects to Ollama for intelligent analysis.
- Web App: UI for document uploads. 
- Note: If you change the ports in the .env file, ensure you use the new ports when accessing the services directly.

# Deployment Options ("Ease of Use" or "Maximum Performance")
You can run this project in two different modes depending on your hardware and performance requirements.

## Option A: Full Docker Stack (All-in-One)
Best for: Linux servers with NVIDIA GPUs or quick testing.
In this mode, everything (including the LLM) runs inside Docker containers.

- Configure Environment: Ensure your .env file points to the internal Docker service:
```env
OLLAMA_HOST=http://ollama:11434
```
- Update Docker Compose:
Ensure the docker-compose.yml includes the ollama and ollama-puller services (uncomment).

- Launch:
```bash
docker-compose up --build
```
Note: On macOS, this mode will be slow as it cannot access the GPU through the Docker virtualization layer.

## Option B: Hybrid Mode (Recommended for Mac M1/M2/M3)
Best for: Maximum performance on Apple Silicon (Metal GPU acceleration).
This mode runs the code in Docker but connects to Ollama running natively on your Mac.
- Install Ollama Native App: Download and install.
- Enable Network Access: By default, Ollama only listens to local requests. To allow Docker to talk to it, run this in your Mac terminal (Mind you may need to restart Ollama after this):
```bash
launchctl setenv OLLAMA_HOST "0.0.0.0"
```

- Configure Environment: Update your .env file to point to the host machine:
```env
OLLAMA_HOST=http://host.docker.internal:11434
```

- Update Docker Compose:
Comment out the ollama and ollama-puller services in docker-compose.yml.
Ensure llm_service has the extra_hosts mapping:
```yaml
llm_service:
  extra_hosts:
    - "host.docker.internal:host-gateway"
```

- Launch:
```bash
docker-compose up --build
```

# Example
![Screenshot 1.png](.menu_data/out/Screenshot%201.png)
![Screenshot 2.png](.menu_data/out/Screenshot%202.png)
![Screenshot 3.png](.menu_data/out/Screenshot%203.png)
