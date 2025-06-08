from flask import Flask
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///parking.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
class User(db.Model):
    id = db.Column(db.Integer,primary_key = True)
    username = db.Column(db.String(50),unique = True,nullable = False)
    password = db.Column(db.String(100),nullable = False) 
    role = db.Column(db.String(10),nullable = False)
    vehicles = db.relationship('Vehicle',backref='owner',lazy=True)
    
class Vehicle(db.Model):
    id = db.Column(db.Integer,primary_key = True)
    vehichle_number = db.Column(db.String(20),unique=True,nullable = False)
    user_id = db.Column(db.Integer,db.ForeignKey('user.id'),nullable = False)
    records = db.relationship('ParkingRecord',backref = 'vehicle',lazy = True)
class Parking_slot(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    slot_number = db.Column(db.String(10), unique = True,nullable = False)
    status = db.Column(db.String(10), nullable = False)
    

class ParkingRecord(db.Model):
    id = db.Column(db.Integer,primary_key  = True)
    vehicle_id = db.Column(db.Integer,db.ForeignKey('vehicle.id'),nullable = False)
    slot_id = db.Column(db.Integer,db.ForeignKey('parking_slot.id'),nullable = False)
    entry_time = db.Column(db.DateTime)
    exit_time = db.Column(db.DateTime)
    slot = db.relationship('Parking_slot')
if __name__ == '__main__' :
    with app.app_context():
        db.create_all()
        print("Database and tables created successfully")
    
    