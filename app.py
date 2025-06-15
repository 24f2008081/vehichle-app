from flask import Flask , render_template,request,redirect,url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from create_db import Vehicle

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///parking.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
vehicle_records = []
total_slots = 10
slots =[{"slot_id":i+1,"occupied":False,"vehicle_number":None}for i in range(total_slots)]
@app.route('/entry-exit',methods = ['GET','POST'])
def entry_exit():
    if request.method =='POST':
        vehicle_number = request.form['vehicle_number']
        action = request.form['action']
        now = datetime.now()
        
        if action == 'entry':
          assigned_slot = None 
          for slot in slots:
              if not slot["occupied"]:
                  slot["occupied"] = True
                  slot["vehicle_number"] = vehicle_number
                  assigned_slot = slot["slot_id"]
                  break
          vehicle = {
                       "vehicle_number":vehicle_number,
                       "entry_time":now,
                       "exit_time" : None,
                       "duration":None,
                       "slot_id" : assigned_slot
            }
          db.session.add(vehicle)
          db.session.commit()
          vehicle_records.append(vehicle)
              
        elif action == 'exit':
            vehicle = Vehicle.query.filter_by(vehicle_number = vehicle_number,exit_time=None).first()
            if vehicle:
                vehicle.exit_time = now
                vehicle.duration = str(now - vehicle.entry_time)
                
            
                for slot in slots:
                       if slot["vehicle_number"]==vehicle_number:
                           slot["occupied"] = False
                           slot["vehicle_number"] = None
                           break
                       
               
        return redirect(url_for('entry_exit'))
    parked = [v for v in vehicle_records if v['exit_time'] is None]
    exited = [v for v in vehicle_records if v['exit_time'] is not None]
    return render_template('entry_exit.html',parked = parked , exited = exited,slots = slots)
def admin():
    return render_template('admin.html',records = vehicle_records)
def reset_records():
    vehicle_records.clear()
    for slot in slots:
        slot["occupied"] = False
        slot["vehicle _number"]= None
    return redirect(url_for('admin'))
if __name__ =='__main__':
    app.run(debug = True)
    
    
    
            
            