# 🌍 Climate AI Agent

A free, local climate-focused AI assistant powered by Ollama and Llama3. No API keys required, no costs, completely private!

##  Overview

This project creates a command-line AI agent that can answer questions about climate change, environmental issues, and sustainability. It runs completely locally on your machine using Ollama and the Llama3 model.

## Features

- **100% Free** - No API costs, no subscriptions
- **Private & Local** - All processing happens on your machine
- **Climate-Focused** - Specialized in environmental topics
- **Easy to Use** - Simple command-line interface
- **No Internet Required** - Works offline after model download

## Quick Start

### Prerequisites
- Windows, Mac, or Linux
- Python 3.8 or higher
- At least 8GB RAM (16GB recommended)
- About 4GB free disk space for the model

### Installation Steps

#### 1. Install Ollama
Download and install Ollama from [https://ollama.com/download](https://ollama.com/download)

#### 2. Download the Llama3 model
Open a terminal and run:
```bash
ollama run llama3
```

This will download the model (about 4GB). Wait for completion.

3. Clone this repository

```bash
git clone https://github.com/shamimlytton2024/climate-ai-agent.git
cd climate-ai-agent
```

4. Set up Python virtual environment

```bash
# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

5. Install dependencies

```bash
pip install langchain-community
```

6. Run the agent

```bash
python agent.py
```

# How to Use

1. Start Ollama (in a separate terminal):
   ```bash
   ollama run llama3
   ```
2. Run the agent (in another terminal):
   ```bash
   python agent.py
   ```
3. Start chatting! Type your questions about climate change, for example:
   · "What causes global warming?"
   · "How can I reduce my carbon footprint?"
   · "Explain renewable energy sources"
   · "What are the effects of deforestation?"
4. Exit by typing exit

# Project Structure

```
climate-ai-agent/
├── agent.py           # Main application code
├── requirements.txt   # Python dependencies
├── .gitignore        # Files to ignore in git
└── README.md         # This documentation
```

# Code Explanation

The agent uses:

· LangChain Community - For Ollama integration
· Ollama - To run Llama3 locally
· Llama3 - The language model (by Meta)

Key code:

```python
from langchain_community.llms import Ollama
import time

# Connect to local Ollama model
llm = Ollama(model="llama3")

# Simple chat loop
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break
    response = llm.invoke(user_input)
    print("AI:", response)
```

# Requirements

· langchain-community - LangChain community integrations
· Python 3.8+
· Ollama with Llama3 model

# Troubleshooting

"Ollama not recognized"

· Make sure Ollama is installed from ollama.com
· Restart your terminal after installation

"Model not found"

· Run ollama run llama3 first to download the model
· Keep Ollama running in a separate terminal

Slow responses

· First response might be slow as the model loads
· Subsequent responses are faster
· Consider using a smaller model: ollama run llama2:7b

# Contributing

Feel free to fork this project and add:

· More climate-specific prompts
· A web interface
· Additional environmental data sources
· Support for other local models

📄 License

This project is open source and available under the MIT License.

# Acknowledgments

· Ollama for making local LLMs easy
· Meta for the Llama3 model
· LangChain for the integration tools

# Contact

Project Link: https://github.com/shamimlytton2024/climate-ai-agent

---

Enjoy your private, free climate AI assistant! 🌱

```

## To add this to your project:

1. Create a new file called `README.md` in your project folder
2. Copy and paste the entire content above
3. Save the file
4. In your terminal, run:
```powershell
git add README.md
git commit -m "Add detailed README"
git push
```

