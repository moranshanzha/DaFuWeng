from backend import create_app, db
from backend.models import User, Log, Resource, LogEntry

app = create_app()

@app.shell_context_processor
def make_shell_context():
    return {'db': db, 'User': User, 'Log': Log, 'Resource': Resource, 'LogEntry': LogEntry}

if __name__ == '__main__':
    app.run(debug=True)
