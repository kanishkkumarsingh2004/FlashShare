from flask import Flask, render_template, request, send_file
from flask_socketio import SocketIO, emit, join_room
import io, random, string, zipfile

app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecretkey'

socketio = SocketIO(app, cors_allowed_origins="*")

# In-memory storage for rooms
# Each room: { 'files': {relative_path: BytesIO}, 'requests': [username] }
rooms = {}

def generate_code():
    return ''.join(random.choices(string.digits, k=6))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/sender')
def sender():
    code = generate_code()
    rooms[code] = {"files": {}, "requests": []}
    return render_template('sender.html', code=code)

@app.route('/receiver')
def receiver():
    return render_template('receiver.html')

# Upload files/folders to memory
@app.route('/upload/<code>', methods=['POST'])
def upload(code):
    if code not in rooms:
        return "Invalid code", 400

    files = request.files.getlist('files')
    for file in files:
        # Store file in memory with relative path
        rooms[code]["files"][file.filename] = io.BytesIO(file.read())

    # Notify receivers that files are ready
    socketio.emit('files_uploaded', {"files": list(rooms[code]["files"].keys())}, room=code)
    return "Uploaded", 200

# Download individual file from memory
@app.route('/download/<code>/<path:filename>')
def download_file(code, filename):
    if code not in rooms or filename not in rooms[code]["files"]:
        return "File not found", 404
    mem_file = rooms[code]["files"][filename]
    mem_file.seek(0)
    return send_file(mem_file, download_name=filename, as_attachment=True)

# Download entire session as ZIP (in memory)
@app.route('/download_zip/<code>')
def download_zip(code):
    if code not in rooms or not rooms[code]["files"]:
        return "No files", 404

    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, 'w') as zipf:
        for path, mem_file in rooms[code]["files"].items():
            mem_file.seek(0)
            zipf.writestr(path, mem_file.read())
    zip_buffer.seek(0)
    return send_file(zip_buffer, download_name=f"{code}.zip", as_attachment=True)

# SocketIO events
@socketio.on('join')
def handle_join(data):
    room_code = data['code']
    join_room(room_code)
    if room_code in rooms:
        emit('requests', rooms[room_code]["requests"])

@socketio.on('request_access')
def handle_request(data):
    code = data['code']
    username = data['username']
    if code in rooms:
        rooms[code]["requests"].append(username)
        emit('new_request', username, room=code)

@socketio.on('approve_request')
def handle_approve(data):
    code = data['code']
    username = data['username']
    if code in rooms:
        emit('access_granted', list(rooms[code]["files"].keys()), room=code)

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000, debug=True)
