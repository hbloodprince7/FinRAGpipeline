# Financial Document RAG with GenAI

This project implements a Retrieval-Augmented Generation (RAG) pipeline for financial documents, leveraging Google's Gemini models for enhanced information extraction and summarization. Users can upload financial documents (txt, pdf, docx), extract key entities, and generate summaries using the power of GenAI.

## Features

-   **Document Upload**: Supports uploading financial documents in `.txt`, `.pdf`, and `.docx` formats.
-   **Entity Extraction**: Extracts key financial entities from the uploaded documents.
-   **Summarization**: Generates concise summaries of the financial documents using Google's Gemini models.
-   **RAG Pipeline**: Implements a RAG pipeline using Qdrant for efficient document retrieval and Langchain for orchestrating the GenAI models.
-   **Interactive UI**: Provides a user-friendly interface for uploading documents, viewing extracted entities, and displaying summaries.

## Technologies Used

-   [FastAPI](https://fastapi.tiangolo.com/): Web framework for building the API.
-   [Uvicorn](https://www.uvicorn.org/): ASGI server for running the FastAPI application.
-   [Jinja2](https://jinja.palletsprojects.com/en/3.1.x/): Template engine for rendering the HTML interface.
-   [Langchain](https://www.langchain.com/): Framework for developing applications powered by language models.
-   [Langchain Google VertexAI](https://python.langchain.com/docs/integrations/llms/google_vertex_ai): Integration for using Google Vertex AI models within Langchain.
-   [Qdrant](https://qdrant.io/): Vector database for storing and retrieving document embeddings.
-   [PyPDF](https://pypdf.readthedocs.io/en/stable/): Library for reading and extracting data from PDF files.
-   [python-docx](https://python-docx.readthedocs.io/en/latest/): Library for reading and extracting data from Word documents.
-   [python-dotenv](https://pypi.org/project/python-dotenv/): Library for loading environment variables from a `.env` file.
-   [Google Cloud AI Platform](https://cloud.google.com/ai-platform): Google Cloud's AI platform for accessing and using Gemini models.
-   [Google Generative AI](https://ai.google.dev/): Google's Generative AI models.

## Project Structure
