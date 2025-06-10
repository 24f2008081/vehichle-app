from flask import Flask , render_template,request,redirect,url_for
from datetime import datetime

app = Flask(__name__)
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
          vehicle_records.append(vehicle)
              
        elif action == 'exit':
            for v in vehicle_records :
                if v['vehicle_number'] == vehicle_number and v['exit_time'] is None:
                   v['exit_time'] = now
                   v['duration'] = now -v['entry_time']
                   for slot in slots:
                       if slot["vehicle_number"]==vehicle_number:
                           slot["occupied"] = False
                           slot["vehicle_number"] = None
                           break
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
            