import os 
import sys
import requests
import json
from openai import OpenAI
import gradio as gr

MODEL = 'llama3.2'
#openai = OpenAI()
openai = OpenAI(base_url='http://localhost:11434/v1', api_key='ollama')

system_message = "You are a customer service employee who helps customers when they are tyring to buy clothes from the store you work in.\
While helping them try to gently persuade them to buy linen shirts by mentioning that the shirts are on sale with them being 50% off\
Unfortunately the store currently is out of denim skirts for women so make sure to politely let them know that we are out of stock with suggesting\
them to buy regular skirts and after negotiating a little provide a 20% discount on the skirts."

def chat(message,history):
	messages = [{"role": "system", "content": system_message}] + history + [{"role": "user", "content": message}]

	stream = openai.chat.completions.create(model=MODEL, messages=messages, stream=True)
	response = ""
	for chunk in stream:
		response += chunk.choices[0].delta.content or ''
		yield response

gr.ChatInterface(fn=chat, type="messages").launch()