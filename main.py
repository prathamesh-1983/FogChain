import asyncio, random
from datetime import datetime
from pathlib import Path
from fastapi import FastAPI, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from app.data import initial_state
from app.engine import propagate_delay, build_snapshot, find_alternatives

BASE=Path(__file__).resolve().parent.parent
app=FastAPI(title="FogChain API",version="1.0.0",description="Deterministic railway delay and connection protection demo")
state=initial_state(); clients=set(); task=None
class DelayRequest(BaseModel):
 train_id:str
 delay_min:int=Field(ge=0,le=360)
class RouteRequest(BaseModel):
 origin:str
 destination:str
async def broadcast():
 payload=build_snapshot(state); dead=[]
 for ws in list(clients):
  try: await ws.send_json(payload)
  except Exception: dead.append(ws)
 for ws in dead: clients.discard(ws)
@app.get("/api/health")
async def health(): return {"status":"ok","service":"FogChain API","mode":"SIMULATED DATA"}
@app.get("/api/state")
async def get_state():
 state["last_updated"]=datetime.now().isoformat(timespec="seconds")
 return build_snapshot(state)
@app.post("/api/delay")
async def set_delay(req:DelayRequest):
 try: event=propagate_delay(state,req.train_id,req.delay_min)
 except ValueError as exc: raise HTTPException(status_code=400,detail=str(exc))
 await broadcast(); return {"event":event,"state":build_snapshot(state)}
@app.post("/api/simulation/start")
async def start():
 state["simulation_running"]=True; await broadcast(); return {"running":True}
@app.post("/api/simulation/stop")
async def stop():
 state["simulation_running"]=False; await broadcast(); return {"running":False}
@app.post("/api/reset")
async def reset():
 global state
 state=initial_state(); await broadcast(); return build_snapshot(state)
@app.post("/api/routes")
async def routes(req:RouteRequest):
 ids={s["id"] for s in state["stations"]}
 if req.origin not in ids or req.destination not in ids: raise HTTPException(400,"Unknown station")
 return {"routes":find_alternatives(state,req.origin,req.destination)}
@app.websocket("/ws")
async def ws_endpoint(ws:WebSocket):
 await ws.accept(); clients.add(ws); await ws.send_json(build_snapshot(state))
 try:
  while True: await ws.receive_text()
 except WebSocketDisconnect: clients.discard(ws)
async def simulation_loop():
 while True:
  await asyncio.sleep(12)
  if state["simulation_running"]:
   t=random.choice(state["trains"]); propagate_delay(state,t["id"],min(90,t["delay_min"]+random.choice([2,3,5,8])))
   await broadcast()
@app.on_event("startup")
async def startup():
 global task; task=asyncio.create_task(simulation_loop())
@app.on_event("shutdown")
async def shutdown():
 if task: task.cancel()
@app.get("/")
async def index(): return FileResponse(BASE/"static"/"index.html")
app.mount("/static",StaticFiles(directory=BASE/"static"),name="static")
