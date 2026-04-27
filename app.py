from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse

# Task list to store data in memory (Requirement: Store tasks)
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
                    tasks.pop(task_id) # [cite: 195]
            
            # Redirect back to home after deletion
            self.send_response(303)
            self.send_header('Location', '/')
            self.end_headers()
            return

        # Handle Home Path (Requirement: View all tasks)
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        
        # HTML Interface
        html = "<h1>Python To-Do Application</h1><ul>"
        if not tasks:
            html += "<li>No tasks found.</li>"
        else:
            for i, task in enumerate(tasks):
                # [cite: 194, 195]
                html += f"<li>{task} <a href='/delete?id={i}' style='color:red; margin-left:10px;'>[Delete]</a></li>"
        html += "</ul>"
        
        # Form to add new tasks (Requirement: Add a new task)
        # [cite: 193]
        html += """
            <hr>
            <h3>Add New Task</h3>
            <form method='POST' action='/add'>
                <input name='new_task' placeholder='Enter task name' required>
                <button type='submit'>Add Task</button>
            </form>
        """
        self.wfile.write(html.encode())

    def do_POST(self):
        # Handle Add Task Path (Requirement: Add a new task)
        if self.path == '/add':
            length = int(self.headers['Content-Length'])
            data = self.rfile.read(length).decode('utf-8')
            parsed_data = urllib.parse.parse_qs(data)
            task_content = parsed_data.get('new_task', [''])[0]
            
            if task_content:
                tasks.append(task_content) # [cite: 193]
            
            # Redirect back to home to view updated list
            self.send_response(303)
            self.send_header('Location', '/')
            self.end_headers()

if __name__ == '__main__':
    # Running on port 5000 as specified in Task 5 [cite: 232]
    server = HTTPServer(('0.0.0.0', 5000), TodoHandler)
    print("Server started on http://localhost:5000")
    server.serve_forever()
