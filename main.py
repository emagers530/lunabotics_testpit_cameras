from nicegui import ui
import csv
import subprocess
from datetime import datetime

def camera_adder_dialog():    
    with ui.dialog() as dialog, ui.card():
        name = ui.input(label='name', placeholder='camera name')
        camera_type = ui.input(label='type', placeholder='camera type')
        address = ui.input(label='address', placeholder='stream address')
        ui.button('Add camera', on_click=lambda: add_camera(name.value, camera_type.value, address.value))
        ui.button('Done', on_click=dialog.close)
    dialog.open()

def add_camera(name, camera_type, address):
    camera = {'name':name, 'camera_type':camera_type, 'address':address}

    with open('cameras.csv', 'a', newline='') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=['name', 'camera_type', 'address'], delimiter=',')
        writer.writerow(camera)

def create_cards():
    card_container.clear()
    
    with open('cameras.csv', 'r', newline='') as csvfile:
        cameras = list(csv.DictReader(csvfile, delimiter=','))

    global buttons
    buttons = []
    with card_container:
        for camera in cameras:
            #start camera stream
            #initialize_camera(camera['name'], camera['camera_type'], camera['address'])
            address = camera['address']
            with ui.card().make_sortable():
                ui.label(f"{camera['name']} ({camera['camera_type']})")
                
                stream_url = f"http://localhost:8889/{camera['address']}"
                            
                #html video element using iframe
                ui.element('iframe').props(
                    f'src="{stream_url}" allow="autoplay; fullscreen" frameborder="0"'
                )
                record = ui.button(icon='videocam', color='red')
                record.on_click(lambda _, a=address, b=record: toggle_record(a, b))

def toggle_record(address, button):
    if address in active_processes:
        proc = active_processes.pop(address)
        try:
            proc.communicate(input=b'q', timeout=5)
        except subprocess.TimeoutExpired:
            proc.terminate()
        finally:
            button.props('icon=videocam color=red')
            button.update()
            ui.notify(f'Stopped recording {address}')

    else: 
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = rf"C:\Users\e magers\Documents\pythonwebui\videos\{address}_{timestamp}.mp4"
        #change to correct output directory
        command = [
            r"C:\ffmpeg\bin\ffmpeg.exe",
            "-fflags", "nobuffer",
            "-flags", "low_delay",
            "-probesize", "32",
            "-analyzeduration", "0",
            "-rtsp_transport", "tcp",
            "-i", f"rtsp://localhost:8554/{address}",
            "-c:v", "copy", "-an",
            output_file
            ]

        proc = subprocess.Popen(command, stdin=subprocess.PIPE)
        active_processes[address] = proc

        button.props('icon=stop color=green')
        ui.notify(f'Recording {address}')

def initialize_camera(name, camera_type, address):
    '''if camera_type == 'ip':
        command = [r"C:\ffmpeg\bin\ffmpeg.exe", "-nostdin", '-re', '-f', 'lavfi', '-i', 'testsrc=size=1280x720:rate=30', 
        '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'ultrafast', '-b:v', '600k', '-c:a', 'libopus', '-ar', 
        '48000', '-ac', '2', '-b:a', '128k', '-f', 'rtsp', f'rtsp://localhost:8554/{address}']

        #initialize ip camera through shell, fully placeholder
        active_processes['name'] = subprocess.Popen(command)
        legacy test pattern generation for IP cameras
    '''

    #change to udev camera path on actual hardware
    if camera_type == 'usb':
        command = [r"C:\ffmpeg\bin\ffmpeg.exe", "-nostdin", '-f', 'dshow', '-i', 'video=Integrated Camera', 
            '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'ultrafast', '-b:v', '600k', '-f', 'rtsp', f'rtsp://localhost:8554/{address}']
        
        #initialize usb camera through shell, replace video name for actual system
        active_processes['name'] = subprocess.Popen(command)


def main():
    global card_container
    global active_processes
    active_processes = {}

    with ui.button(icon='menu'):
        with ui.menu():
            ui.menu_item('Add A Camera', on_click=camera_adder_dialog)
            ui.menu_item('Reload Cameras', on_click=create_cards)

    card_container = ui.column()
    create_cards()

    ui.run()

    
    

if __name__ in {"__main__", "__mp_main__"}:
    main()