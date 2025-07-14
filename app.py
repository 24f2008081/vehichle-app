from flask import render_template,request,redirect,url_for
from datetime import datetime
from db_setup import app,db
from models import Vehicle, User , ParkingLot, Reservation,ParkingSpot,ParkingRecord
from flask import session , flash

total_slots = 10
slots =[{"slot_id":i+1,"occupied":False,"vehicle_number":None}for i in range(total_slots)]
app.secret_key = 'agri_super_secret_123'
@app.route('/entry-exit',methods = ['GET','POST'])
def entry_exit():
    if request.method =='POST':
        vehicle_number = request.form['vehicle_number']
        action = request.form['action']
        now = datetime.now()
        
        if action == 'entry':
          assigned_spot = ParkingSpot.query.filter_by(status='A').first()
          if assigned_spot:
              assigned_spot.status = 'O'
              
              vehicle = Vehicle(
          
                       vehicle_number = vehicle_number,
                       entry_time = now,
                       exit_time = None,
                       duration= None,
                       slot_id =  assigned_spot.id
               ) 
              db.session.add(vehicle)
              db.session.commit()
              
        elif action == 'exit':
            vehicle = Vehicle.query.filter_by(vehicle_number = vehicle_number,exit_time=None).first()
            if vehicle:
                vehicle.exit_time = now
                vehicle.duration = str(now - vehicle.entry_time)
                
                spot = ParkingSpot.query.get(vehicle.slot_id)
                if spot:
                     spot.status = 'A'
                db.session.commit()       
               
        return redirect(url_for('entry_exit'))
    lots = ParkingLot.query.all()
    for lot in lots:
        lot.spots = ParkingSpot.query.filter_by(lot_id = lot.id).all()
    parked = Vehicle.query.filter_by(exit_time=None).all()
    exited = Vehicle.query.filter(Vehicle.exit_time.isnot(None)).all()
    
    return render_template('entry_exit.html',parked = parked , exited = exited,lots = lots)

@app.route('/admin')
def admin():
    if not session.get('admin_logged_in'):
        return redirect(url_for('login')) 
    records = Vehicle.query.all()
    lots = ParkingLot.query.all()
    for lot in lots:
        lot.spots = ParkingSpot.query.filter_by(lot_id = lot.id).all()
    return render_template('admin.html', records = records , lots = lots)
    
    lots = ParkingLot.query.all()
    for lot in lots:
        lot.spots = ParkingSpot.query.filter_by(lot_id = lot.id).all()
    return render_template('admin.html', lots = lots)
@app.route('/reset-records' , methods = ['POST'])
def reset_records():
    if not session.get('admin_logged_in'):
        return redirect(url_for('user_login'))
    Reservation.query.delete()
    ParkingSpot.query.delete()
    Vehicle.query.delete()
    ParkingRecord.query.delete()
    
    db.session.commit()
    lots = ParkingLot.query.all()
    for lot in lots:
        
        for i in range(5):
            new_spot = ParkingSpot(lot_id = lot.id, status= 'A')
            db.session.add(new_spot)
        lot.max_spots = 5
    db.session.commit()
            
    flash('All records have been reset successfully!')
    return redirect(url_for('admin'))
@app.route('/login',methods = ['GET','POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username = username, password = password , role = 'admin').first()
        if user:
            session['admin_logged_in'] = True
            return redirect(url_for('admin'))
        else:
            flash("Invalid credentials.Please try again.")
    return render_template('login.html')
@app.route('/logout')
def logout():
    session.pop('admin_logged_in', None)
    return redirect(url_for('login'))
@app.route('/register', methods=['GET','POST'])
def register():
    if request.method =='POST':
        username = request.form['username']
        password = request.form['password']
        
        if User.query.filter_by(username = username).first():
           flash('Username already taken')
           return render_template('register.html')
        new_user = User(username  = username , password = password, role = 'user')
        db.session.add(new_user)
        db.session.commit()
        flash('Registration successful. Please login.')
        return redirect(url_for('user_login'))
    return render_template('register.html')
@app.route('/user-login', methods = ['GET','POST'])
def user_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = User.query.filter_by(username=username, password = password,role = 'user').first()
        if user:
            session['user_logged_in'] = True
            session['user_id'] = user.id
            flash("Login successful")
            return redirect(url_for('entry_exit'))
        else:
            flash('Invalid credentials')
            return render_template('user_login.html')
            
    return render_template('user_login.html')
@app.route('/user-logout')
def user_logout():
    session.pop('user_logged_in', None)
    session.pop('user_id',None)
    return redirect(url_for('user_login'))
@app.route('/dashboard')
def dashboard():
    if not session.get('user_logged_in'):
        return redirect(url_for('user_login'))
    lots = ParkingLot.query.all()
    return render_template('dashboard.html',lots = lots)
@app.route('/my-reservations')
def my_reservations():
    if not session.get('user_logged_in'):
        return redirect(url_for('user_login'))
    reservations = Reservation.query.filter_by(user_id = session['user_id']).all()
    return render_template('my_reservations.html',reservations = reservations)
@app.route('/reserve/<int:spot_id>', methods = ['POST'])
def reserve_spot(spot_id):
    if not session.get('user_logged_in'):
        return redirect(url_for('user_login'))
    user_id = session['user_id']
    spot = ParkingSpot.query.get_or_404(spot_id)
    
    spot.status = 'R'
    
    reservation = Reservation(
            user_id = user_id,
            spot_id = spot_id,
            parking_time = datetime.now(),
            leaving_time = None,
            cost = 0
        )
        
    db.session.add(reservation)
    db.session.commit()
    return redirect(url_for('dashboard'))
@app.route('/vacate/<int:reservation_id>')
def vacate(reservation_id):
    
    reservation= Reservation.query.get_or_404(reservation_id)
    if  reservation.leaving_time is None:
        reservation.leaving_time = datetime.now()
        duration = (datetime.now() - reservation.parking_time).total_seconds()/3600
        reservation.cost = duration*reservation.spot.lot.price_per_hour
        spot = ParkingSpot.query.get(reservation.spot_id)
        if spot:
            spot.status = 'A'
        db.session.commit()
    return redirect(url_for('my_reservations'))
@app.route('/manage-spots/<int:lot_id>', methods = ['GET','POST'])
def manage_spots(lot_id):
    lot = ParkingLot.query.get_or_404(lot_id)
    if request.method == 'POST':
        action = request.form['action']
        if action == 'add':
            new_spot = ParkingSpot(lot_id = lot_id, status = 'A')
            db.session.add(new_spot)
            lot.max_spots += 1
        elif action == 'remove':
            last_spot = ParkingSpot.query.filter_by(lot_id = lot_id).order_by(ParkingSpot.id.desc()).first()
            if last_spot and last_spot.status == 'A':
                db.session.delete(last_spot)
                lot.max_spots -= 1
        db.session.commit()
        return redirect(url_for('manage_spots', lot_id = lot_id))
    return render_template('manage_spots.html', lot = lot)
@app.route('/')
def home():
    return redirect(url_for('register'))
if __name__ =='__main__':
    app.run(debug = True)
        
    
    
    
            
            