import http.server
from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse

tasks = []

class TodoHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        # DELETE TASK LOGIC
        if self.path.startswith('/delete'):
            query = urllib.parse.urlparse(self.path).query
            params = urllib.parse.parse_qs(query)
            task_id_list = params.get('id')

            if task_id_list:
                task_id = int(task_id_list[0])
                if 0 <= task_id < len(tasks):
                    tasks.pop(task_id)

            self.send_response(303)
            self.send_header('Location', '/')
            self.end_headers()
            return

        # HOME PAGE RENDER
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()

        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Python Todo</title>
            <style>
                body {
                    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
                    background-color: #191919;
                    color: #e6e6e6;
                    display: flex;
                    justify-content: center;
                    padding: 40px 0;
                    margin: 0;
                }
                .main-wrapper {
                    display: flex;
                    gap: 20px;
                    width: 95%;
                    max-width: 1100px;
                }
                .input-section, .list-container {
                    background: #202020;
                    border: 1px solid #2a2a2a;
                    border-radius: 10px;
                }
                .input-section { flex: 1; }
                .list-section { flex: 1.5; }
                h2 { margin: 0; padding: 16px; font-size: 15px; border-bottom: 1px solid #2a2a2a; }
                .form-padding { padding: 20px; }
                label { font-size: 12px; color: #9b9b9b; margin-bottom: 6px; display: block; }
                input {
                    width: 100%;
                    padding: 10px;
                    margin-bottom: 15px;
                    background: #191919;
                    border: 1px solid #2a2a2a;
                    border-radius: 6px;
                    color: #e6e6e6;
                    box-sizing: border-box;
                }
                input:focus { border-color: #3b82f6; outline: none; }
                .add-btn {
                    background: #3b82f6;
                    border: none;
                    padding: 10px;
                    width: 100%;
                    color: white;
                    border-radius: 6px;
                    cursor: pointer;
                    font-weight: bold;
                }
                .add-btn:hover { background: #2563eb; }
                .task-list-header {
                    background: #202020;
                    border: 1px solid #2a2a2a;
                    border-bottom: none;
                    border-radius: 10px 10px 0 0;
                }
                .list-container { padding: 20px; border-radius: 0 0 10px 10px; min-height: 200px; }
                .task-card {
                    display: flex;
                    justify-content: space-between;
                    align-items: center;
                    padding: 12px;
                    margin-bottom: 10px;
                    background: #262626;
                    border: 1px solid #333;
                    border-radius: 6px;
                }
                .task-info { font-size: 14px; }
                .task-info strong { font-size: 11px; color: #3b82f6; text-transform: uppercase; margin-right: 5px; }
                .del-btn {
                    color: #ff6b6b;
                    text-decoration: none;
                    font-size: 18px;
                    padding: 0 5px;
                }
                .empty-msg { text-align: center; color: #555; padding: 40px; }
                footer { position: fixed; bottom: 10px; width: 100%; text-align: center; font-size: 11px; color: #444; }
            </style>
        </head>
        <body>
            <div class="main-wrapper">
                <div class="input-section">
                    <h2>New Task</h2>
                    <div class="form-padding">
                        <form method='POST' action='/add'>
                            <label>Task Name</label>
                            <input type="text" name='new_task' placeholder="What needs to be done?" required>
                            <label>Description</label>
                            <input type="text" placeholder="Optional details">
                            <label>Due Date</label>
                            <input type="date">
                            <button type="submit" class="add-btn">Create Task</button>
                        </form>
                    </div>
                </div>
                <div class="list-section">
                    <h2 class="task-list-header">Active Tasks</h2>
                    <div class="list-container">
        """

        if not tasks:
            html += '<div class="empty-msg">No tasks yet.</div>'
        else:
            for i, task in enumerate(tasks):
                html += f"""
                <div class="task-card">
                    <div class="task-info">
                        <strong>Task {i+1}</strong> {task}
                    </div>
                    <a href='/delete?id={i}' class='del-btn'>&times;</a>
                </div>
                """

        html += """
                    </div>
                </div>
            </div>
            <footer>© 2026 Python To-Do • Containerized on Zorin OS</footer>
        </body>
        </html>
        """
        self.wfile.write(html.encode())

    def do_POST(self):
        if self.path == '/add':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length).decode('utf-8')
            parsed_data = urllib.parse.parse_qs(post_data)

            task_content = parsed_data.get('new_task', [''])[0]
            if task_content:
                tasks.append(task_content)

            self.send_response(303)
            self.send_header('Location', '/')
            self.end_headers()

if __name__ == '__main__':
    server = HTTPServer(('0.0.0.0', 5000), TodoHandler)
    print("Server started on http://localhost:5000")
    server.serve_forever()
