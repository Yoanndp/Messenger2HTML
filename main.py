import json
from datetime import datetime
import os

def generate_html_conversation(json_file, output_file):
    try:
        with open(json_file, 'r', encoding='utf-8', errors='replace') as f:
            data = json.load(f)
    except UnicodeDecodeError as e:
        print(f"Error reading the JSON file: {e}")
        return
    
    participants = data.get('participants', [])
    messages = data.get('messages', [])
    thread_name = data.get('threadName', 'Conversation')
    
    html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{thread_name}</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background-color: #f9f9f9;
                color: #333;
                line-height: 1.6;
                margin: 20px;
                padding: 10px;
            }}
            .message {{
                margin-bottom: 20px;
                padding: 10px;
                border: 1px solid #ddd;
                border-radius: 5px;
                background: #fff;
            }}
            .sender {{
                font-weight: bold;
                color: #007BFF;
            }}
            .timestamp {{
                font-size: 0.9em;
                color: #666;
            }}
            .text {{
                margin-top: 10px;
            }}
            .media {{
                margin-top: 10px;
            }}
            .reaction {{
                font-size: 0.9em;
                color: #888;
                margin-left: 10px;
            }}
        </style>
    </head>
    <body>
        <h1>Conversation: {thread_name}</h1>
        <p>Participants: {', '.join(participants)}</p>
    """
    
    for msg in messages:
        sender = msg.get('senderName', 'Unknown')
        text = msg.get('text', '')
        timestamp = datetime.fromtimestamp(msg.get('timestamp', 0) / 1000).strftime('%Y-%m-%d %H:%M:%S')
        reactions = ", ".join([f"{reaction['reaction']} by {reaction['actor']}" for reaction in msg.get('reactions', [])])
        
        html += f"""
        <div class="message">
            <div class="sender">{sender}</div>
            <div class="timestamp">{timestamp}</div>
            <div class="text">{text}</div>
        """
        
        for media in msg.get('media', []):
            media_uri = media.get('uri')
            if media_uri:
                ext = os.path.splitext(media_uri)[1].lower()
                if ext in ['.jpg', '.jpeg', '.png', '.gif']:
                    html += f'<div class="media"><img src="{media_uri}" alt="Image"></div>'
                elif ext in ['.wav', '.mp3']:
                    html += f'<div class="media"><audio controls src="{media_uri}">Your browser does not support the audio element.</audio></div>'
                elif ext in ['.mp4', '.webm']:
                    html += f'<div class="media"><video controls src="{media_uri}">Your browser does not support the video element.</video></div>'
                else:
                    html += f'<div class="media"><a href="{media_uri}" target="_blank">Download {os.path.basename(media_uri)}</a></div>'
        
        if reactions:
            html += f'<div class="reaction">Reactions: {reactions}</div>'
        
        html += "</div>"
    
    html += """
    </body>
    </html>
    """
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f"HTML conversation saved to {output_file}")

generate_html_conversation('message.json', 'message.html')