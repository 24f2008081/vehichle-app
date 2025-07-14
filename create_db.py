
from app import  db
from models import ParkingLot,ParkingSpot,User
from app import app

def create_initial_data():
        db.create_all()
       
            
        if ParkingLot.query.count() == 0:
            lots = [
                ParkingLot(name = "City center lot", price_per_hour = 20.0,address = "Main Road, Block A", pincode = "123456"),
                ParkingLot(name = "Mall Parking", price_per_hour = 15.0, address = "Mall Street , Block B", pincode = "654321"),
                ParkingLot(name = "Hospital Parking", price_per_hour = 10.0, address = "Hospital Road", pincode = "234567"),
                ParkingLot(name = "University Lot", price_per_hour = 10.0, address = "Campus Block",pincode = "345678"),
                ParkingLot(name = "Airport Parking", price_per_hour = 25.0, address = "Airport Terminal", pincode = "987654")
                
                
            ]
            db.session.bulk_save_objects(lots)
            db.session.commit()
            all_lots = ParkingLot.query.all()
            for lot in all_lots:
                
              for i in range(5):
                spot = ParkingSpot(lot_id= lot.id,status = 'A')
                db.session.add(spot)
              lot.max_spots = 5
            db.session.commit()
            print("5 lots with 5 spots each created")
def create_default_admin():
  if not User.query.filter_by(role = 'admin').first():
    admin = User(username = 'admin', password = 'admin123', role = 'admin')
    db.session.add(admin)
    db.session.commit()
    print("Default admin created : username = 'admin', password = 'admin123")

with app.app_context():
 create_initial_data()
 create_default_admin()
         