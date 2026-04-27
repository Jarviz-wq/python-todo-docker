import http.server
from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse

# Task list to store data in memory (Requirement: Store tasks)
#
tasks = []

class TodoHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Handle Delete Path (Requirement: Delete a task)
        if self.path.startswith('/delete'):
            query = urllib.parse.urlparse(self.path).query
            params = urllib.parse.parse_qs(query)
            task_id_list = params.get('id')
            
            if task_id_list:
                task_id = int(task_id_list[0])
                if 0 <= task_id < len(tasks):
                    tasks.pop(task_id) #
            
            # Redirect back to home after deletion
            self.send_response(303)
            self.send_header('Location', '/')
            self.send_headers()
            return

        # Handle Home Path (Requirement: View all tasks)
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()

        # HTML Interface with Reference-Matched Modern UI
        html = """
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Python Todo Application</title>
            <style>
                body { font-family: 'Segoe UI', Tahoma, sans-serif; background-color: #eef2f7; display: flex; justify-content: center; padding: 40px 0; margin: 0; }
                .main-wrapper { display: flex; gap: 25px; width: 90%; max-width: 1000px; }
                
                /* Left Panel - Task Input */
                .input-section { flex: 1; background: white; padding: 0; border-radius: 10px; box-shadow: 0 4px 15px rgba(0,0,0,0.05); height: fit-content; overflow: hidden; }
                .input-section h2 { background-color: #5e35b1; color: white; margin: 0; padding: 20px; font-size: 18px; }
                .form-padding { padding: 25px; }
                label { display: block; margin-bottom: 8px; font-weight: 600; color: #444; font-size: 14px; }
                input[type="text"], input[type="date"] { width: 100%; padding: 12px; border: 1px solid #ddd; border-radius: 5px; margin-bottom: 20px; box-sizing: border-box; }
                .add-btn { background-color: #00acc1; color: white; border: none; padding: 14px; border-radius: 5px; font-weight: bold; cursor: pointer; width: 100%; transition: 0.3s; }
                .add-btn:hover { background-color: #00838f; }

                /* Right Panel - Task List */
                .list-section { flex: 1.5; }
                .task-list-header { background-color: #43a047; color: white; padding: 20px; border-radius: 10px 10px 0 0; margin: 0; font-size: 18px; }
                .list-container { background: white; padding: 25px; border-radius: 0 0 10px 10px; box-shadow: 0 4px 15px rgba(0,0,0,0.05); min-height: 300px; }
                .task-card { background: #fafafa; border: 1px solid #eee; border-radius: 8px; padding: 15px; margin-bottom: 12px; display: flex; justify-content: space-between; align-items: center; }
                .task-info { color: #333; font-size: 15px; }
                .task-info strong { color: #5e35b1; margin-right: 5px; }
                .del-btn { background-color: #e53935; color: white; text-decoration: none; padding: 8px 12px; border-radius: 4px; font-size: 12px; font-weight: bold; }
                .del-btn:hover { background-color: #b71c1c; }
                .empty-msg { text-align: center; color: #888; margin-top: 50px; border: 2px dashed #eee; padding: 20px; border-radius: 8px; }
                footer { position: fixed; bottom: 10px; width: 100%; text-align: center; font-size: 12px; color: #888; }
            </style>
        </head>
        <body>
            <div class="main-wrapper">
                <div class="input-section">
                    <h2>+ Add New Task</h2>
                    <div class="form-padding">
                        <form method='POST' action='/add'>
                            <label>Task Name</label>
                            <input type="text" name='new_task' placeholder='Enter task name...' required>
                            <label>Description (Optional)</label>
                            <input type="text" placeholder='Add a description...'>
                            <label>Due Date (Optional)</label>
                            <input type="date">
                            <button class="add-btn" type='submit'>+ Add Task</button>
                        </form>
                    </div>
                </div>

                <div class="list-section">
                    <h2 class="task-list-header">Your Tasks</h2>
                    <div class="list-container">
        """

        if not tasks:
            html += '<div class="empty-msg">No tasks yet. Start by adding one on the left!</div>'
        else:
            for i, task in enumerate(tasks):
                html += f"""
                <div class="task-card">
                    <div class="task-info">
                        <strong>Task #{i+1}:</strong> {task}
                    </div>
                    <a href='/delete?id={i}' class='del-btn'>Delete</a>
                </div>
                """

        html += """
                    </div>
                </div>
            </div>
            <footer>© 2026 Python To-Do Application. All rights reserved.</footer>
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

            # --- CRITICAL REDIRECT LOGIC ---
            self.send_response(303)
            self.send_header('Location', '/')
            self.end_headers()

if __name__ == '__main__':
    # Running on port 5000 as specified in Task 5
    server = HTTPServer(('0.0.0.0', 5000), TodoHandler)
    print("Server started on http://localhost:5000")
    server.serve_forever()

