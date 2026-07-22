from fastapi import FastAPI, Depends, HTTPException, status, Security, Query
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from pydantic import BaseModel
import bcrypt
import jwt
import threading
import paho.mqtt.client as mqtt_client
from paho.mqtt.client import CallbackAPIVersion
import json
import io
import csv
import random
from datetime import datetime, timedelta

# --- KONFIGURASI KEAMANAN & DATABASE ---
SECRET_KEY = "kunci_rahasia_enterprise_valen_2026"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 120

DATABASE_URL = "mysql+pymysql://root:@localhost/db_piezo_pro"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

app = FastAPI(title="Piezoelektrik API", version="3.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- MODEL DATABASE (ORM) ---
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), nullable=False)
    email = Column(String(120), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), default="visitor") 

class SensorLog(Base):
    __tablename__ = "sensor_logs"
    id = Column(Integer, primary_key=True, index=True)
    tegangan = Column(Float, default=0.0)
    arus = Column(Float, default=0.0)
    daya = Column(Float, default=0.0)
    acc_x = Column(Float, default=0.0)
    acc_y = Column(Float, default=0.0)
    acc_z = Column(Float, default=0.0)
    status_mesin = Column(String(50), default="Normal")
    waktu = Column(DateTime, default=datetime.now)

Base.metadata.create_all(bind=engine)

# --- THREAD MQTT ---
def run_mqtt_logger():
    def on_connect(client, userdata, flags, reason_code, properties=None):
        if reason_code == 0:
            print("[Backend] Mesin Perekam menyala. Berlangganan ke EMQX/HiveMQ...")
            client.subscribe("piezopro/valen/data")
        else:
            print(f"[Backend] Gagal terhubung ke Broker, kode: {reason_code}")
    
    def on_message(client, userdata, msg):
        try:
            data = json.loads(msg.payload.decode())
            db = SessionLocal()
            new_log = SensorLog(
                tegangan=float(data.get("tegangan", 0.0)),
                arus=float(data.get("arus", 0.0)),
                daya=float(data.get("daya", 0.0)),
                acc_x=float(data.get("acc_x", 0.0)),
                acc_y=float(data.get("acc_y", 0.0)),
                acc_z=float(data.get("acc_z", 0.0)),
                status_mesin=str(data.get("status", "Normal"))
            )
            db.add(new_log)
            db.commit()
            db.close()
        except Exception as e:
            print(f"[DATABASE ERROR] Gagal menyimpan log: {e}")
            
    random_logger_id = f"FastAPI_Logger_Valen_{random.randint(1000, 9999)}"
    
    # Menggunakan VERSION2 agar terminal lebih bersih dari warning
    client = mqtt_client.Client(callback_api_version=CallbackAPIVersion.VERSION2, client_id=random_logger_id)
    client.on_connect = on_connect
    client.on_message = on_message
    
    try:
        client.connect("broker.emqx.io", 1883, 60)
        client.loop_forever()
    except Exception as e:
        print(f"[Backend MQTT Error] Gagal menyambung: {e}")

threading.Thread(target=run_mqtt_logger, daemon=True).start()

# --- SCHEMA PYDANTIC ---
class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

class RoleUpdate(BaseModel):
    role: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

security = HTTPBearer()

def get_current_user(credentials: HTTPAuthorizationCredentials = Security(security)):
    token = credentials.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Token tidak valid")

def get_current_admin(credentials: HTTPAuthorizationCredentials = Security(security)):
    payload = get_current_user(credentials)
    if payload.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Akses Ditolak. Khusus Admin.")
    return payload

# --- ENDPOINT AUTENTIKASI ---
@app.post("/api/register")
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(status_code=400, detail="Email sudah terdaftar")
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(user.password.encode('utf-8'), salt).decode('utf-8')
    new_user = User(username=user.username, email=user.email, password_hash=hashed_password)
    db.add(new_user)
    db.commit()
    return {"message": "Registrasi berhasil!"}

@app.post("/api/login")
def login_user(user: UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user or not bcrypt.checkpw(user.password.encode('utf-8'), db_user.password_hash.encode('utf-8')):
        raise HTTPException(status_code=401, detail="Email atau password salah")
    
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode = {"sub": db_user.email, "username": db_user.username, "role": db_user.role, "exp": expire}
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return {"access_token": encoded_jwt, "token_type": "bearer", "username": db_user.username, "role": db_user.role}

# --- ENDPOINT SENSOR  ---
@app.get("/api/sensor/recent")
def get_recent_data(db: Session = Depends(get_db)):
    data = db.query(SensorLog).order_by(SensorLog.id.desc()).limit(20).all()
    return data[::-1] 

@app.get("/api/sensor/history")
def get_history_data(
    start: str = Query(None), 
    end: str = Query(None), 
    status_mesin: str = Query("Semua", alias="status"), 
    page: int = Query(1), 
    limit: int = Query(50), 
    db: Session = Depends(get_db)
):
    query = db.query(SensorLog)
    
    if start and end:
        end_date = f"{end} 23:59:59"
        query = query.filter(SensorLog.waktu.between(start, end_date))
        
    if status_mesin != "Semua" and status_mesin:
        query = query.filter(SensorLog.status_mesin == status_mesin)
        
    total_data = query.count()
    offset = (page - 1) * limit
    data = query.order_by(SensorLog.id.desc()).offset(offset).limit(limit).all()
    
    return {
        "total": total_data,
        "page": page,
        "limit": limit,
        "data": data
    }

@app.get("/api/sensor/export")
def export_sensor_data(
    start: str = Query(None), 
    end: str = Query(None), 
    status_mesin: str = Query("Semua", alias="status"),
    user: dict = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    # Menyaring data CSV persis seperti tabel di UI
    query = db.query(SensorLog)
    
    if start and end:
        end_date = f"{end} 23:59:59"
        query = query.filter(SensorLog.waktu.between(start, end_date))
        
    if status_mesin != "Semua" and status_mesin:
        query = query.filter(SensorLog.status_mesin == status_mesin)
        
    logs = query.order_by(SensorLog.id.desc()).limit(2000).all()
    
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["ID", "Waktu Pencatatan", "Tegangan (V)", "Arus (mA)", "Daya (mW)", "Getaran X", "Getaran Y", "Getaran Z", "Status Mesin"])
    
    for log in logs:
        # PENGAMAN: Jika database kebetulan kosong waktunya, tulis "-" agar tidak crash
        waktu_str = log.waktu.strftime("%Y-%m-%d %H:%M:%S") if log.waktu else "-"
        writer.writerow([log.id, waktu_str, log.tegangan, log.arus, log.daya, log.acc_x, log.acc_y, log.acc_z, log.status_mesin])
    
    output.seek(0)
    return StreamingResponse(
        output, 
        media_type="text/csv", 
        headers={"Content-Disposition": f"attachment; filename=Laporan_Piezo_{datetime.now().strftime('%Y%m%d')}.csv"}
    )

# --- ENDPOINT CRUD ADMIN ---
@app.get("/api/admin/users")
def get_all_users(admin_data: dict = Depends(get_current_admin), db: Session = Depends(get_db)):
    users = db.query(User).all()
    return [{"id": u.id, "username": u.username, "email": u.email, "role": u.role} for u in users]

@app.put("/api/admin/users/{user_id}/role")
def update_user_role(user_id: int, role_data: RoleUpdate, admin_data: dict = Depends(get_current_admin), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if user.email == admin_data.get("sub"):
        raise HTTPException(status_code=400, detail="Tidak bisa mengubah peran sendiri")
    user.role = role_data.role
    db.commit()
    return {"message": "Berhasil"}

@app.delete("/api/admin/users/{user_id}")
def delete_user(user_id: int, admin_data: dict = Depends(get_current_admin), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    db.delete(user)
    db.commit()
    return {"message": "Berhasil dihapus"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)