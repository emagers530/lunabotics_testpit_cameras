from nicegui import ui

@ui.page('/')
def main_page():
    ui.colors(primary='#1976D2', secondary='#26A69A')
    
    with ui.column().classes('w-full items-center p-6 bg-gray-900 min-h-screen text-white'):
        ui.label('Windows MediaMTX WebRTC Dashboard').classes('text-3xl font-bold mb-6 tracking-wide')
        
        with ui.card().classes('w-full max-w-4xl bg-gray-800 p-4 rounded-xl shadow-2xl border border-gray-700'):
            
            stream_url = "http://localhost:8889/mystream?autoplay=true&controls=true&muted=true"
            
            # Native NiceGUI iframe element
            ui.element('iframe').props(
                f'src="{stream_url}" allow="autoplay; fullscreen" frameborder="0"'
            ).classes('w-full aspect-video bg-black rounded-lg')
            
            with ui.row().classes('w-full justify-between items-center mt-4 px-2'):
                ui.badge('Status: Live', color='green').classes('text-sm px-3 py-1')
                ui.label('Backend: MediaMTX Windows Binary').classes('text-gray-400 text-sm')

ui.run(port=8080, title="NiceGUI WebRTC Stream")

