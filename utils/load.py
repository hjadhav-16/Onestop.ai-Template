from typing import Any, Dict
from pathlib import Path
import json
import base64
import yaml
from yaml.loader import SafeLoader
import streamlit as st
import toml
# import pickle 
# import os
# import torch 
# import numpy as np
import base64
# import logging
# import click

# IMPORTANT: Following Librarires not required!!! # 
# from auto_gptq import AutoGPTQForCausalLM
# from huggingface_hub import hf_hub_download
# from langchain.embeddings import HuggingFaceInstructEmbeddings
# from langchain.llms import HuggingFacePipeline, LlamaCpp
# from langchain.memory import ConversationBufferMemory
# from langchain.prompts import PromptTemplate
# from langchain.document_loaders import UnstructuredPDFLoader, OnlinePDFLoader, PyPDFLoader
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain import HuggingFaceHub
# from langchain.embeddings.openai import OpenAIEmbeddings
# from langchain.indexes import VectorstoreIndexCreator
# from langchain.text_splitter import CharacterTextSplitter
# from langchain.vectorstores import Chroma
# from langchain.llms import LlamaCpp
# from langchain import HuggingFaceHub
# from langchain.chains.question_answering import load_qa_chain
# import torchvision
# from langchain.document_loaders import WebBaseLoader
# from langchain.embeddings import HuggingFaceEmbeddings
# from langchain.vectorstores import FAISS
# from langchain.chains import RetrievalQA
# from langchain.llms import OpenAI
# import openai




#@st.cache(allow_output_mutation=True, ttl=300)
def get_project_root() -> str:
    """Returns project root path.

    Returns
    -------
    str
        Project root path.
    """
    return str(Path(__file__).parent.parent)

def load_auth_config(auth_config: str) -> Dict[Any, Any]:
    """Loads auth configuration file.

    Parameters
    ----------
    auth_config : str
        Filename of auth configuration file.

    Returns
    -------
    dict
        auth configuration file.
    """   
    file_path = Path(get_project_root()) / f"config/{auth_config}"
    with file_path.open() as file:
        config = yaml.load(file, Loader=SafeLoader)
    return config

def load_config(
    config_streamlit_filename: str) -> Dict[Any, Any]:
    """Loads configuration files.

    Parameters
    ----------
    config_streamlit_filename : str
        Filename of lib configuration file.

    Returns
    -------
    dict
        Lib configuration file.
    """
    config_streamlit = toml.load(Path(get_project_root()) / f"config/{config_streamlit_filename}")
    return dict(config_streamlit)


# if __name__ == '__main__':
#     print(load_config("config_streamlit.toml"))

# load lottie files
@st.cache_resource 
def load_lottiefile(filepath: str):
    with open(filepath, "r") as f:
        return json.load(f)
    
@st.cache_resource    
def load_base64_image(image_path):
    with open(image_path, "rb") as img_file:
            base64_image = base64.b64encode(img_file.read()).decode()
            
    return base64_image


# @st.cache_data
# def load_model(device_type, model_id, model_basename=None):
#     """
#     Select a model for text generation using the HuggingFace library.
#     If you are running this for the first time, it will download a model for you.
#     subsequent runs will use the model from the disk.

#     Args:
#         device_type (str): Type of device to use, e.g., "cuda" for GPU or "cpu" for CPU.
#         model_id (str): Identifier of the model to load from HuggingFace's model hub.
#         model_basename (str, optional): Basename of the model if using quantized models.
#             Defaults to None.

#     Returns:
#         HuggingFacePipeline: A pipeline object for text generation using the loaded model.

#     Raises:
#         ValueError: If an unsupported model or device type is provided.
#     """
#     logging.info(f"Loading Model: {model_id}, on: {device_type}")
#     logging.info("This action can take a few minutes!")

#     if model_basename is not None:
#         if ".ggml" in model_basename:
#             logging.info("Using Llamacpp for GGML quantized models")
#             model_path = hf_hub_download(repo_id=model_id, filename=model_basename)
#             max_ctx_size = 4096
#             kwargs = {
#                 "model_path": model_path,
#                 "n_ctx": max_ctx_size,
#                 "max_tokens": max_ctx_size,
#             }
#             if device_type.lower() == "mps":
#                 kwargs["n_gpu_layers"] = 1000
#             if device_type.lower() == "cuda":
#                 kwargs["n_gpu_layers"] = 1000
#                 kwargs["n_batch"] = max_ctx_size
#             return LlamaCpp(**kwargs)
#         else:
#             # The code supports all huggingface models that end with GPTQ and have some variation
#             # of .no-act.order or .safetensors in their HF repo.
#             logging.info("Using AutoGPTQForCausalLM for quantized models")

#             if ".safetensors" in model_basename:
#                 # Remove the ".safetensors" ending if present
#                 model_basename = model_basename.replace(".safetensors", "")

#             tokenizer = AutoTokenizer.from_pretrained(model_id, use_fast=True)
#             logging.info("Tokenizer loaded")

#             model = AutoGPTQForCausalLM.from_quantized(
#                 model_id,
#                 model_basename=model_basename,
#                 use_safetensors=True,
#                 trust_remote_code=True,
#                 device="cuda:0",
#                 use_triton=False,
#                 quantize_config=None,
#             )
#     elif device_type.lower() == "cuda":
#         # The code supports all huggingface models that end with -HF or which have a .bin
#         # file in their HF repo.
#         logging.info("Using AutoModelForCausalLM for full models")
#         tokenizer = AutoTokenizer.from_pretrained(model_id)
#         logging.info("Tokenizer loaded")

#         model = AutoModelForCausalLM.from_pretrained(
#             model_id,
#             device_map="auto",
#             torch_dtype=torch.float16,
#             low_cpu_mem_usage=True,
#             trust_remote_code=True,
#             # max_memory={0: "15GB"} # Uncomment this line if you encounter CUDA out of memory errors
#         )
#         model.tie_weights()
#     else:
#         logging.info("Using LlamaTokenizer")
#         tokenizer = LlamaTokenizer.from_pretrained(model_id)
#         model = LlamaForCausalLM.from_pretrained(model_id)

#     # Load configuration from the model to avoid warnings
#     generation_config = GenerationConfig.from_pretrained(model_id)

#     # Create a pipeline for text generation
#     pipe = pipeline(
#         "text-generation",
#         model=model,
#         tokenizer=tokenizer,
#         max_length=2048,
#         temperature=0,
#         top_p=0.95,
#         repetition_penalty=1.15,
#         generation_config=generation_config,
#     )

#     local_llm = HuggingFacePipeline(pipeline=pipe)
#     logging.info("Local LLM Loaded")

#     return local_llm
