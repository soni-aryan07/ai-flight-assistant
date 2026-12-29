import os
from dotenv import load_dotenv
import gradio as gr
from assistant import chat

load_dotenv(override=True)

# Function to show messages in the chatbot
def put_message_in_chatbot(message, history):
    return "", history + [{'role': 'user', 'content': message}]

# Defining UI

with gr.Blocks() as ui:
    with gr.Row():
        chatbot = gr.Chatbot(height= 500, type= 'messages')
        image_output = gr.Image(height= 500, interactive= False)

    with gr.Row():
        audio_output = gr.Audio(autoplay= True)

    with gr.Row():
        message = gr.Textbox(label='Chat with our AI Assistant')
        memory = gr.State([])

    message.submit(fn= put_message_in_chatbot, inputs= [message, chatbot], outputs= [message, chatbot]).then(
        fn= chat, inputs= [chatbot, memory], outputs= [chatbot, audio_output, image_output, memory]
    )
    chatbot.clear(lambda: [], outputs= memory)

ui.launch(inbrowser=True, auth= ((os.getenv("APP_USER"), os.getenv("APP_PASSWORD"))))
