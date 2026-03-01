# Paper Minecraft - Penguin Edition
# Run this file in Pythonista 3 on iPad!
# Make sure index.html is in the same folder.

import ui
import os

# Find index.html in the same folder as this script
script_dir = os.path.dirname(os.path.abspath(__file__))
html_path = os.path.join(script_dir, 'index.html')

with open(html_path, 'r') as f:
    html_content = f.read()

webview = ui.WebView()
webview.name = 'Paper Minecraft - Penguin Edition'
webview.scales_page_to_fit = True
webview.load_html(html_content)
webview.present('fullscreen', hide_title_bar=True)
