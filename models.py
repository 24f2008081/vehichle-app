from db_setup import db



class User(db.Model):
    id = db.Column(db.Integer,primary_key = True)
    username = db.Column(db.String(50),unique = True,nullable = False)
    password = db.Column(db.String(100),nullable = False) 
    role = db.Column(db.String(10),nullable = False)
    vehicles = db.relationship('Vehicle',backref='owner',lazy=True)
    
class Vehicle(db.Model):
    id = db.Column(db.Integer,primary_key = True)
    vehicle_number = db.Column(db.String(20),nullable = False)
    entry_time = db.Column(db.DateTime)
    exit_time = db.Column(db.DateTime)
    duration = db.Column(db.String(50))
    slot_id = db.Column(db.String(10))
    user_id = db.Column(db.Integer,db.ForeignKey('user.id'))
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
class ParkingLot(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(100), nullable = False)
    address = db.Column(db.String(200))
    pincode = db.Column(db.String(10))
    max_spots = db.Column(db.Integer, default = 0)
    price_per_hour = db.Column(db.Float) 
    spots = db.relationship('ParkingSpot',backref = 'lot',lazy = True)   
class ParkingSpot(db.Model):
    id = db.Column(db.Integer,primary_key = True)
    lot_id = db.Column(db.Integer,db.ForeignKey('parking_lot.id'),nullable = False)
    status = db.Column(db.String(1),default='A')
    reservations = db.relationship('Reservation',back_populates= 'spot', lazy = True)
class Reservation(db.Model):
    id = db.Column(db.Integer , primary_key = True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable = False)
    spot_id = db.Column(db.Integer, db.ForeignKey('parking_spot.id'), nullable = False)
    parking_time = db.Column(db.DateTime)
    leaving_time = db.Column(db.DateTime)
    cost = db.Column(db.Float)
    spot = db.relationship('ParkingSpot', back_populates = 'reservations')