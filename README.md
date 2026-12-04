# mini-RAG

This is a minimal implementation of the RAG (Retrieval-Augmented Generation) model for question answering.

## Requirements

- Python 3.10 or later

### Install Python using MiniConda

1. Download and install MiniConda from the [official MiniConda website](https://docs.anaconda.com/free/miniconda/#quick-command-line-install).
2. Create a new environment using the following command:
```bash
conda create -n mini-rag-app python=3.10
```
3. Activate the environment:
```bash
conda activate mini-rag-app
```

### (Optional) Setup your command line interface for better readability

```bash
export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\$ "
```

## Installation

### Install the required packages

```bash
pip install -r requirements.txt
```

### Setup the environment variables

Copy the example environment file and update it with your configuration values:

```bash
cp .env.example .env
```

Set your environment variables in the `.env` file, such as `OPENAI_API_KEY`.

## run the fast apiserver 
```bash
$ uvicorn main:app --reload --host 0.0.0.0 --port 5000
``` 
## you will find the post man collection inside assets folder
/assets/mini-rag-app.postman_collection.json