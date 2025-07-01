
from db_setup import app, db
from models import User,ParkingLot,ParkingSpot

with app.app_context():
        db.create_all()
        
    
        if not User.query.filter_by(username='admin').first():
            admin = User(username = 'admin', password = 'admin123' , role = 'admin')
            db.session.add(admin) 
            db.session.commit()
            print("Admin user created")
        if not ParkingLot.query.first():
            lot = ParkingLot(
                name = "City Center Lot",
                address = "Main Road, Block A",
                pin_code= "123456",
                max_spots = 5,
                price_per_hour= 20.0
                
            )
            db.session.add(lot)
            db.session.commit()
            print("Parking lot added")
            
            for i in range(1,6):
                spot = ParkingSpot(lot_id= lot.id,status = 'A')
                db.session.add(spot)
            db.session.commit()
            print("5 parking spots created")              