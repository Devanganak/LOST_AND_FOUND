from flask import Flask, request, jsonify, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///lostfound.db'
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  

db = SQLAlchemy(app)


if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])


# Database Models
class Item(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    item_type = db.Column(db.String(10))  # "lost" or "found"
    title = db.Column(db.String(100))
    description = db.Column(db.Text)
    location = db.Column(db.String(100))
    image_filename = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    item_id = db.Column(db.Integer)
    content = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# Routes
@app.route('/')
def home():
    return jsonify({'message': 'Lost & Found Flask API is running'})



def handle_report(item_type):
    data = request.form
    image = request.files.get('image')
    filename = None

    if image:
        filename = secure_filename(image.filename)
        image_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        image.save(image_path)

    item = Item(
        item_type=item_type,
        title=data.get('title'),
        description=data.get('description'),
        location=data.get('location'),
        image_filename=filename
    )
    db.session.add(item)
    db.session.commit()
    return jsonify({'message': f'{item_type.capitalize()} item reported successfully'}), 201

@app.route('/report/lost', methods=['POST'])
def report_lost():
    return handle_report('lost')

@app.route('/report/found', methods=['POST'])
def report_found():
    return handle_report('found')

@app.route('/items', methods=['GET'])
def get_all_items():
    return get_items_by_type(None)

@app.route('/items/lost', methods=['GET'])
def get_lost_items():
    return get_items_by_type('lost')

@app.route('/items/found', methods=['GET'])
def get_found_items():
    return get_items_by_type('found')

def get_items_by_type(item_type):
    query = Item.query
    if item_type:
        query = query.filter_by(item_type=item_type)
    items = query.order_by(Item.created_at.desc()).all()
    result = []
    for item in items:
        result.append({
            'id': item.id,
            'type': item.item_type,
            'title': item.title,
            'description': item.description,
            'location': item.location,
            'image_url': f"http://localhost:5000/uploads/{item.image_filename}" if item.image_filename else None
        })
    return jsonify(result)

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/message', methods=['POST'])
def send_message():
    data = request.get_json()
    item_id = data.get('item_id')
    content = data.get('content')

    if not item_id or not content:
        return jsonify({'error': 'Missing item_id or content'}), 400

    msg = Message(item_id=item_id, content=content)
    db.session.add(msg)
    db.session.commit()
    return jsonify({'message': 'Message sent successfully'}), 201

@app.route('/messages/<int:item_id>', methods=['GET'])
def get_messages(item_id):
    messages = Message.query.filter_by(item_id=item_id).all()
    return jsonify([
        {
            'id': m.id,
            'content': m.content,
            'created_at': m.created_at.isoformat()
        } for m in messages
    ])

# Run the app
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
